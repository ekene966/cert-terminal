'use strict';
/* ============ PYTHON SANDBOX (Pyodide in a Web Worker) ============ */
const PY_URL='https://cdn.jsdelivr.net/npm/pyodide@0.26.4/';
/* Integrity pins: file path relative to PY_URL -> SHA-256 hex. Generate with tools/pyodide-pins.sh and paste here.
   While a file has no pin, trust-on-first-use applies: its hash is remembered on first download and every later load must match. */
const PY_PINS={};
/* Pure decision used by the worker: 'ok' (matches a pin or the remembered hash), 'new' (first sight, remember it), 'bad' (mismatch). */
function pyCheck(rel,hash,pins,known){
  if(pins&&Object.prototype.hasOwnProperty.call(pins,rel))return pins[rel]===hash?'ok':'bad';
  if(known)return known===hash?'ok':'bad';
  return'new';
}
const PY_HARNESS=[
'import json, sys, io',
'def _run(src, entry, cases_json, setup):',
'    cases = json.loads(cases_json)',
'    out = {"loaded": True, "error": "", "stdout": "", "results": []}',
'    buf = io.StringIO()',
'    old = sys.stdout',
'    sys.stdout = buf',
'    sns = {}',
'    try:',
'        ns = {"__name__": "__ticket__"}',
'        try:',
'            if setup:',
'                exec(setup, sns)',
'        except BaseException as e:',
'            out["loaded"] = False',
'            out["error"] = "Test setup failed: " + type(e).__name__ + ": " + str(e)',
'        if out["loaded"]:',
'            try:',
'                exec(compile(src, "script.py", "exec"), ns)',
'            except BaseException as e:',
'                out["loaded"] = False',
'                out["error"] = type(e).__name__ + ": " + str(e)',
'        if out["loaded"]:',
'            fn = ns.get(entry)',
'            if not callable(fn):',
'                out["loaded"] = False',
'                out["error"] = "The function " + entry + "() is not defined"',
'            else:',
'                for c in cases:',
'                    r = {"ok": False, "got": "", "err": ""}',
'                    rs = sns.get("RESET")',
'                    if callable(rs):',
'                        rs()',
'                    try:',
'                        res = fn(*json.loads(c["args"]))',
'                        got = json.loads(json.dumps(res))',
'                        r["got"] = json.dumps(got)',
'                        r["ok"] = (got == json.loads(c["expect"]))',
'                    except BaseException as e:',
'                        r["err"] = type(e).__name__ + ": " + str(e)',
'                    out["results"].append(r)',
'    finally:',
'        sys.stdout = old',
'        out["stdout"] = buf.getvalue()[:1500]',
'        cl = sns.get("CLEANUP")',
'        if callable(cl):',
'            cl()',
'        for n in sns.get("STUBS", []):',
'            sys.modules.pop(n, None)',
'    return json.dumps(out)'
].join('\n');

/* Runs inside the worker. Kept as a plain function so it can be stringified into a Blob. */
function pyWorkerMain(){
  let py=null;
  const origFetch=typeof self.fetch==='function'?self.fetch.bind(self):null,origImport=typeof self.importScripts==='function'?self.importScripts.bind(self):null;
  let BASE='',PINS={};
  async function sha256(buf){const h=await crypto.subtle.digest('SHA-256',buf);return Array.from(new Uint8Array(h)).map(b=>b.toString(16).padStart(2,'0')).join('')}
  function integrityError(msg){const e=new Error(msg);e.integrity=true;return e}
  async function cached(url,name){
    const c=await caches.open(name);let r=await c.match(url),fresh=false;
    if(!r){r=await origFetch(url);if(!r.ok)throw new Error('Could not download '+url+' ('+r.status+')');fresh=true}
    if(BASE&&url.indexOf(BASE)===0&&crypto&&crypto.subtle){
      const rel=url.slice(BASE.length),hk=BASE+'__sha256__/'+rel;
      const hash=await sha256(await r.clone().arrayBuffer());
      const kr=await c.match(hk),known=kr?await kr.text():'';
      const verdict=pyCheck(rel,hash,PINS,known);
      if(verdict==='bad'){try{await c.delete(url);await c.delete(hk)}catch(x){}throw integrityError('Integrity check failed for '+rel+'. The file does not match what was trusted before. Reload to download it again, or contact the app owner.')}
      if(verdict==='new')await c.put(hk,new Response(hash));
    }
    if(fresh)await c.put(url,r.clone());
    return r;
  }
  self.onmessage=async function(e){
    const m=e.data;
    try{
      if(m.type==='init'){
        let entry=m.url+'pyodide.js';BASE=m.url;PINS=m.pins||{};
        // Offline support: serve the runtime from the Cache API (filled on first use). Falls back to the plain network path when caches are unavailable.
        if(typeof caches!=='undefined'&&origFetch&&origImport&&m.cache){
          try{
            const base=m.url;
            const js=await (await cached(base+'pyodide.js',m.cache)).text();
            const asm=await (await cached(base+'pyodide.asm.js',m.cache)).text();
            const asmUrl=URL.createObjectURL(new Blob([asm],{type:'text/javascript'}));
            entry=URL.createObjectURL(new Blob([js],{type:'text/javascript'}));
            self.fetch=function(u,o){const x=typeof u==='string'?u:(u&&u.url)||String(u);return x.indexOf(base)===0?cached(x,m.cache):origFetch(u,o)};
            self.importScripts=function(){return origImport.apply(self,Array.prototype.map.call(arguments,u=>u===base+'pyodide.asm.js'?asmUrl:u))};
          }catch(err){if(err&&err.integrity)throw err;if(origFetch)self.fetch=origFetch;if(origImport)self.importScripts=origImport;entry=m.url+'pyodide.js'}
        }
        importScripts(entry);
        py=await loadPyodide({indexURL:m.url});
        py.runPython(m.harness);
        self.postMessage({id:m.id,ok:true});
      }else if(m.type==='run'){
        py.globals.set('_src',m.src);py.globals.set('_entry',m.entry);py.globals.set('_cases',m.cases);py.globals.set('_setup',m.setup||'');
        const r=py.runPython('_run(_src, _entry, _cases, _setup)');
        self.postMessage({id:m.id,ok:true,result:r});
      }
    }catch(err){
      self.postMessage({id:m.id,ok:false,error:String(err&&err.message||err)});
    }
  };
}

const PyRunner={
  w:null,ready:null,seq:0,pending:new Map(),
  supported(){try{return typeof Worker!=='undefined'&&typeof Blob!=='undefined'&&typeof URL!=='undefined'&&typeof URL.createObjectURL==='function'}catch(e){return false}},
  call(msg,ms){
    return new Promise((res,rej)=>{
      const id=++this.seq;msg.id=id;
      const t=setTimeout(()=>{this.pending.delete(id);rej(new Error('timeout'))},ms);
      this.pending.set(id,{res:v=>{clearTimeout(t);res(v)},rej:e=>{clearTimeout(t);rej(e)}});
      try{this.w.postMessage(msg)}catch(e){clearTimeout(t);this.pending.delete(id);rej(e)}
    });
  },
  kill(){
    if(this.w){try{this.w.terminate()}catch(e){}}
    this.w=null;this.ready=null;
    for(const p of this.pending.values())p.rej(new Error('stopped'));
    this.pending.clear();
  },
  start(){
    if(this.ready)return this.ready;
    const blob=new Blob([pyCheck.toString()+'\n('+pyWorkerMain.toString()+')()'],{type:'text/javascript'});
    const w=new Worker(URL.createObjectURL(blob));this.w=w;
    w.onmessage=e=>{const p=this.pending.get(e.data.id);if(p){this.pending.delete(e.data.id);e.data.ok?p.res(e.data):p.rej(new Error(e.data.error))}};
    w.onerror=()=>{this.kill()};
    this.ready=this.call({type:'init',url:PY_URL,cache:PY_CACHE,harness:PY_HARNESS,pins:PY_PINS},120000).catch(err=>{this.kill();throw err});
    return this.ready;
  },
  async run(src,entry,tests,setup){
    await this.start();
    try{
      const r=await this.call({type:'run',src,entry,cases:JSON.stringify(tests),setup:setup||''},6000);
      return JSON.parse(r.result);
    }catch(e){
      if(e.message==='timeout'){this.kill();return{timeout:true}}
      throw e;
    }
  }
};

function parseTests(entry,arr){
  if(typeof entry!=='string'||!/^[A-Za-z_]\w*$/.test(entry)||!Array.isArray(arr)||arr.length<3||arr.length>10)return null;
  const out=[];
  for(const c of arr){
    try{const a=JSON.parse(c.args),e=JSON.parse(c.expected);if(!Array.isArray(a))return null;out.push({args:JSON.stringify(a),expect:JSON.stringify(e)})}
    catch(x){return null}
  }
  return out;
}
const T=(args,expect)=>({args:JSON.stringify(args),expect:JSON.stringify(expect)});
const FL=(ip,user)=>`Oct 25 03:11:02 gw01 sshd[912]: Failed password for ${user||'root'} from ${ip} port 4022 ssh2`;
const OKL=ip=>`Oct 25 03:12:10 gw01 sshd[915]: Accepted password for alice from ${ip} port 5011 ssh2`;
const IFACES='Interface              IP-Address      OK? Method Status                Protocol\nGigabitEthernet0/0     192.168.1.1     YES manual up                    up\nGigabitEthernet0/1     unassigned      YES unset  administratively down down\nVlan1                  10.0.0.2        YES NVRAM  up                    down';
const WEB=(code)=>`10.0.0.1 - - [25/Oct/2026:03:11:02 +0000] "GET /index.html HTTP/1.1" ${code} 512`;

const PY_TICKETS=[
 {d:'AU-Py',code:true,cl:'python',entry:'top_failed',
  ticket:'Ticket #6001: "We suspect SSH brute-force attempts on gw01. Which source IPs fail the most?" The auth.log lines look like: Failed password for root from 203.0.113.9 port 4022 ssh2',
  prompt:'Write a function top_failed(lines, n=3). It takes a list of auth.log lines and returns a list of [ip, count] pairs for the IPs with the most "Failed password" lines, highest count first. Ties: the IP that is smaller as a plain string comes first. Ignore every other kind of line. Return at most n pairs.',
  instr:'Only define the function. No file reading or input() is needed. The first two tests are shown to you; the rest are hidden.',
  model:'import re\nfrom collections import Counter\n\ndef top_failed(lines, n=3):\n    counts = Counter()\n    for line in lines:\n        if "Failed password" in line:\n            m = re.search(r"from (\\d+\\.\\d+\\.\\d+\\.\\d+)", line)\n            if m:\n                counts[m.group(1)] += 1\n    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))\n    return [[ip, c] for ip, c in ranked[:n]]',
  rubric:'Efficient single pass with a regex or split to get the IP, Counter or dict for tallying, deterministic tie-break, slices to n. Style and readability only; correctness is judged by tests.',
  tests:[
   T([[FL('203.0.113.9'),FL('203.0.113.9'),FL('203.0.113.9'),FL('198.51.100.7'),FL('198.51.100.7'),FL('192.0.2.1')]],[['203.0.113.9',3],['198.51.100.7',2],['192.0.2.1',1]]),
   T([[OKL('10.0.0.5'),FL('10.0.0.5'),OKL('10.0.0.5')]],[['10.0.0.5',1]]),
   T([[]],[]),
   T([[FL('9.9.9.9'),FL('10.1.1.1'),FL('9.9.9.9'),FL('10.1.1.1')]],[['10.1.1.1',2],['9.9.9.9',2]]),
   T([[FL('1.1.1.1'),FL('1.1.1.1'),FL('2.2.2.2')],1],[['1.1.1.1',2]]),
   T([[FL('203.0.113.9','invalid user admin'),FL('203.0.113.9')]],[['203.0.113.9',2]]),
   T([[FL('1.1.1.1'),FL('2.2.2.2'),FL('3.3.3.3'),FL('4.4.4.4')]],[['1.1.1.1',1],['2.2.2.2',1],['3.3.3.3',1]])
  ]},
 {d:'AU-Py',code:true,cl:'python',entry:'down_hosts',
  ticket:'Ticket #6007: "The monitoring API lists our devices. Give me the hostnames of every device that is down." The JSON is already downloaded and parsed into a list of dicts like {"hostname": "sw1", "status": "up"}.',
  prompt:'Write a function down_hosts(devices) that returns a list of hostnames whose status is "down" (ignore upper/lower case), keeping the original order. Skip entries that have no hostname or no status.',
  instr:'The network call itself (requests.get with a timeout and error handling) is covered in the lesson; here you only process the parsed data.',
  model:'def down_hosts(devices):\n    result = []\n    for d in devices:\n        if not isinstance(d, dict):\n            continue\n        host, status = d.get("hostname"), d.get("status")\n        if host and isinstance(status, str) and status.lower() == "down":\n            result.append(host)\n    return result',
  rubric:'Defensive handling of missing keys (dict.get), case-insensitive comparison, preserves order, no mutation of the input.',
  tests:[
   T([[{hostname:'sw1',status:'up'},{hostname:'sw2',status:'down'},{hostname:'sw3',status:'down'}]],['sw2','sw3']),
   T([[{hostname:'r1',status:'DOWN'},{hostname:'r2',status:'Down'},{hostname:'r3',status:'up'}]],['r1','r2']),
   T([[]],[]),
   T([[{hostname:'a'},{status:'down'},{hostname:'b',status:'down'}]],['b']),
   T([[{hostname:'x',status:'up'}]],[]),
   T([[{hostname:'z',status:null},{hostname:'y',status:'down'}]],['y'])
  ]},
 {d:'AU-Py',code:true,cl:'python',entry:'in_subnet',
  ticket:'Ticket #6012: "Which of these addresses belong to the 10.20.30.0/26 subnet? We exported the list from the DHCP logs and some lines are garbage."',
  prompt:'Write a function in_subnet(ips, cidr) that returns the list of strings from ips that are valid IP addresses inside the network cidr, keeping the original order. Invalid strings must be skipped without crashing.',
  instr:'Use the standard library.',
  model:'import ipaddress\n\ndef in_subnet(ips, cidr):\n    net = ipaddress.ip_network(cidr, strict=False)\n    result = []\n    for ip in ips:\n        try:\n            if ipaddress.ip_address(ip) in net:\n                result.append(ip)\n        except ValueError:\n            continue\n    return result',
  rubric:'Uses the ipaddress module, membership test, ValueError handling, returns original strings in order.',
  tests:[
   T([['10.20.30.5','10.20.31.5','10.20.30.60'],'10.20.30.0/26'],['10.20.30.5','10.20.30.60']),
   T([['10.20.30.0','10.20.30.63','10.20.30.64'],'10.20.30.0/26'],['10.20.30.0','10.20.30.63']),
   T([['999.1.1.1','abc','','10.20.30.7'],'10.20.30.0/26'],['10.20.30.7']),
   T([[],'10.0.0.0/8'],[]),
   T([['::1','10.1.2.3'],'10.0.0.0/8'],['10.1.2.3']),
   T([['192.168.1.9','192.168.1.1'],'192.168.1.0/24'],['192.168.1.9','192.168.1.1'])
  ]},
 {d:'AU-Py',code:true,cl:'python',entry:'parse_interfaces',
  ticket:'Ticket #6020: "Our inventory script needs the interface table from show ip interface brief as structured data." The raw output is one string with a header line and one line per interface.',
  prompt:'Write a function parse_interfaces(output) that turns the text of "show ip interface brief" into a dict keyed by interface name. Each value is a dict with keys "ip", "status" and "protocol". Skip the header line and blank lines. Note that a status can be two words, such as "administratively down".',
  instr:'Columns: Interface, IP-Address, OK?, Method, Status, Protocol.',
  model:'def parse_interfaces(output):\n    result = {}\n    for line in output.splitlines():\n        parts = line.split()\n        if len(parts) < 6 or parts[0] == "Interface":\n            continue\n        result[parts[0]] = {\n            "ip": parts[1],\n            "status": " ".join(parts[4:-1]),\n            "protocol": parts[-1],\n        }\n    return result',
  rubric:'Splits on whitespace, anchors the status as everything between Method and the last column, skips header and short lines.',
  tests:[
   T([IFACES],{'GigabitEthernet0/0':{ip:'192.168.1.1',status:'up',protocol:'up'},'GigabitEthernet0/1':{ip:'unassigned',status:'administratively down',protocol:'down'},Vlan1:{ip:'10.0.0.2',status:'up',protocol:'down'}}),
   T(['Interface IP-Address OK? Method Status Protocol'],{}),
   T([''],{}),
   T(['\n\nLoopback0 1.1.1.1 YES manual up up\n\n'],{Loopback0:{ip:'1.1.1.1',status:'up',protocol:'up'}}),
   T(['Gi0/2 unassigned YES unset down down'],{'Gi0/2':{ip:'unassigned',status:'down',protocol:'down'}})
  ]},
 {d:'AU-Py',code:true,cl:'python',entry:'status_counts',
  ticket:'Ticket #6031: "The web team wants to know how many requests got each HTTP status code in yesterday\'s access log."',
  prompt:'Write a function status_counts(lines) that takes access-log lines like: 10.0.0.1 - - [25/Oct/2026:03:11:02 +0000] "GET /index.html HTTP/1.1" 200 512 and returns a dict mapping each status code (as a string) to how many lines had it. Lines without a status code are ignored.',
  instr:'The status code is the three-digit number right after the closing quote of the request.',
  model:'import re\nfrom collections import Counter\n\ndef status_counts(lines):\n    counts = Counter()\n    for line in lines:\n        m = re.search(r\'" (\\d{3}) \', line)\n        if m:\n            counts[m.group(1)] += 1\n    return dict(counts)',
  rubric:'Regex or split anchored on the request quotes, Counter or dict, returns a plain dict with string keys.',
  tests:[
   T([[WEB(200),WEB(404),WEB(200)]],{'200':2,'404':1}),
   T([[WEB(500)]],{'500':1}),
   T([[]],{}),
   T([['garbage line',WEB(301),'another one']],{'301':1}),
   T([[WEB(200),WEB(200),WEB(200),WEB(503),WEB(503)]],{'200':3,'503':2})
  ]},
 {d:'AU-Py',code:true,cl:'python',entry:'mac_valid',
  ticket:'Ticket #6040: "The asset import keeps rejecting devices. Validate the MAC addresses before we load the file."',
  prompt:'Write a function mac_valid(s) that returns True only if s is a MAC address written as six pairs of hexadecimal digits separated by ":" or by "-" (the same separator everywhere). Upper and lower case are both fine. Everything else returns False.',
  instr:'Examples that are valid: 00:1A:2B:3C:4D:5E and 00-1a-2b-3c-4d-5e.',
  model:'import re\n\ndef mac_valid(s):\n    return bool(re.fullmatch(r"([0-9A-Fa-f]{2})([:-])(?:[0-9A-Fa-f]{2}\\2){4}[0-9A-Fa-f]{2}", s))',
  rubric:'Regex with fullmatch (or equivalent split-and-check) enforcing six pairs, consistent separator, hex digits only.',
  tests:[
   T(['00:1A:2B:3C:4D:5E'],true),
   T(['00-1a-2b-3c-4d-5e'],true),
   T(['00:1A-2B:3C:4D:5E'],false),
   T(['00:1A:2B:3C:4D'],false),
   T(['GG:1A:2B:3C:4D:5E'],false),
   T(['001A.2B3C.4D5E'],false),
   T([''],false),
   T(['00:1A:2B:3C:4D:5E:6F'],false)
  ]}
];

const PY_REQUESTS_STUB=[
'import sys, types, time',
'_state = {}',
'class RequestException(Exception):',
'    pass',
'class HTTPError(RequestException):',
'    pass',
'class Timeout(RequestException):',
'    pass',
'class ConnectionError(RequestException):',
'    pass',
'class _Resp:',
'    def __init__(self, status=200, data=None, bad_json=False):',
'        self.status_code = status',
'        self._data = data',
'        self._bad = bad_json',
'    def raise_for_status(self):',
'        if self.status_code >= 400:',
'            raise HTTPError(str(self.status_code) + " error")',
'    def json(self):',
'        if self._bad:',
'            raise ValueError("response is not valid JSON")',
'        return self._data',
'DEVICES = [{"hostname": "sw1", "status": "up"}, {"hostname": "sw2", "status": "down"}, {"hostname": "r1", "status": "DOWN"}]',
'def get(url, timeout=None, **kw):',
'    if timeout is None:',
'        raise AssertionError("requests.get() was called without a timeout")',
'    n = _state.get(url, 0) + 1',
'    _state[url] = n',
'    if "ok.example" in url:',
'        return _Resp(200, DEVICES)',
'    if "err500" in url:',
'        return _Resp(500, None)',
'    if "slow" in url:',
'        raise Timeout("timed out")',
'    if "badjson" in url:',
'        return _Resp(200, None, True)',
'    if "flaky" in url:',
'        if n < 3:',
'            raise ConnectionError("connection reset")',
'        return _Resp(200, {"ok": True, "attempt": n})',
'    if "dead" in url:',
'        raise ConnectionError("connection refused")',
'    return _Resp(404, None)',
'_mod = types.ModuleType("requests")',
'_mod.get = get',
'_mod.RequestException = RequestException',
'_mod.exceptions = types.SimpleNamespace(RequestException=RequestException, HTTPError=HTTPError, Timeout=Timeout, ConnectionError=ConnectionError)',
'sys.modules["requests"] = _mod',
'_real_sleep = time.sleep',
'time.sleep = lambda s: None',
'STUBS = ["requests"]',
'def RESET():',
'    _state.clear()',
'def CLEANUP():',
'    time.sleep = _real_sleep'
].join('\n');
const DEVJ=(devs)=>JSON.stringify({devices:devs});
const PY_TICKETS_2=[
 {d:'AU-Py',code:true,cl:'python',entry:'extract_active_devices',
  ticket:'Ticket #6050: "The inventory export is JSON text. I need the list of devices that have at least one interface that is up." Sometimes the export is truncated or empty.',
  prompt:'Write a function extract_active_devices(json_text). json_text is a string like {"devices": [{"name": "sw1", "interfaces": [{"name": "Gi0/1", "status": "up"}]}]}. Return a sorted list (no duplicates) of device names that have at least one interface whose status is "up". If the text is not valid JSON or does not have the expected shape, return an empty list instead of crashing.',
  instr:'Use the json module. Think about which exceptions json.loads can raise and what happens with missing keys.',
  model:'import json\n\ndef extract_active_devices(json_text):\n    try:\n        data = json.loads(json_text)\n        devices = data["devices"]\n    except (ValueError, TypeError, KeyError):\n        return []\n    if not isinstance(devices, list):\n        return []\n    names = set()\n    for dev in devices:\n        if not isinstance(dev, dict):\n            continue\n        name = dev.get("name")\n        for itf in dev.get("interfaces") or []:\n            if isinstance(itf, dict) and itf.get("status") == "up" and name:\n                names.add(name)\n                break\n    return sorted(names)',
  rubric:'try/except around json.loads and key access, shape validation, dict.get for optional keys, set for uniqueness, sorted result. Style only; correctness is judged by tests.',
  tests:[
   T([DEVJ([{name:'sw2',interfaces:[{name:'g1',status:'up'}]},{name:'sw1',interfaces:[{name:'g1',status:'down'},{name:'g2',status:'up'}]},{name:'r1',interfaces:[{name:'g1',status:'down'}]}])],['sw1','sw2']),
   T(['{bad json'],[]),
   T([''],[]),
   T([DEVJ([])],[]),
   T(['{"devices": null}'],[]),
   T(['[1,2,3]'],[]),
   T([DEVJ([{name:'a',interfaces:[{status:'up'}]},{name:'a',interfaces:[{status:'up'}]}])],['a']),
   T([DEVJ([{name:'b'},{name:'c',interfaces:null},{name:'d',interfaces:[{status:'up'}]}])],['d'])
  ]},
 {d:'AU-Py',code:true,cl:'python',entry:'parse_port',
  ticket:'Ticket #6055: "The firewall rule importer crashes on weird port values from the spreadsheet." Values can be numbers, text with spaces, or garbage.',
  prompt:'Write a function parse_port(value) that returns the port as an int if value is a valid TCP/UDP port (1 to 65535), otherwise None. value may be an int or a string with optional surrounding spaces. Booleans, negative numbers, decimals, text with letters, empty strings and None must all return None. The function must never raise.',
  instr:'Remember that bool is a subclass of int in Python.',
  model:'def parse_port(value):\n    if isinstance(value, bool):\n        return None\n    if isinstance(value, int):\n        port = value\n    elif isinstance(value, str):\n        text = value.strip()\n        if not (text.isascii() and text.isdigit()):\n            return None\n        port = int(text)\n    else:\n        return None\n    return port if 1 <= port <= 65535 else None',
  rubric:'Handles bool before int, strips whitespace, validates digits before converting, range check, never raises.',
  tests:[
   T(['443'],443),T([' 22 '],22),T([8080],8080),T(['0'],null),T(['65536'],null),T(['65535'],65535),
   T(['80a'],null),T(['-5'],null),T([''],null),T([null],null),T([true],null),T(['3.14'],null),T([['80']],null)
  ]},
 {d:'AU-Py',code:true,cl:'python',entry:'fetch_with_retry',setup:null,
  ticket:'Ticket #6060: "The inventory API drops connections now and then. The nightly script should retry before giving up." In this exercise requests is a test double provided by the sandbox: it never touches the network, and time.sleep does nothing so tests run fast.',
  prompt:'Write a function fetch_with_retry(url, attempts=3). Call requests.get(url, timeout=5) up to attempts times. On success (HTTP status below 400) return the parsed JSON. If a requests exception happens (including HTTP errors from raise_for_status), wait with exponential backoff (1 s, 2 s, 4 s, ...) using time.sleep and try again, but do not sleep after the last failed attempt. If every attempt fails, return None.',
  instr:'Always pass a timeout. Catch requests.exceptions.RequestException.',
  model:'import time\nimport requests\n\ndef fetch_with_retry(url, attempts=3):\n    for i in range(attempts):\n        try:\n            r = requests.get(url, timeout=5)\n            r.raise_for_status()\n            return r.json()\n        except requests.exceptions.RequestException:\n            if i < attempts - 1:\n                time.sleep(2 ** i)\n    return None',
  rubric:'Loop with attempt counter, timeout on every call, narrow exception handling, exponential backoff, no sleep after the final attempt, returns None on failure.',
  tests:[
   T(['https://flaky.example/data'],{ok:true,attempt:3}),
   T(['https://flaky.example/data',2],null),
   T(['https://dead.example/x'],null),
   T(['https://flaky.example/data',5],{ok:true,attempt:3}),
   T(['https://missing.example/x'],null),
   T(['https://ok.example/list'],[{hostname:'sw1',status:'up'},{hostname:'sw2',status:'down'},{hostname:'r1',status:'DOWN'}])
  ]},
 {d:'AU-Py',code:true,cl:'python',entry:'down_devices',setup:null,
  ticket:'Ticket #6066: "Pull the device list from the monitoring API and give me the hostnames that are down. If the API is unhappy, just give me an empty list, do not crash the report." In this exercise requests is a test double: it never touches the network.',
  prompt:'Write a function down_devices(base_url). GET base_url + "/api/devices" with a timeout of 10 seconds, raise for HTTP errors, parse the JSON (a list of {"hostname": ..., "status": ...}) and return the hostnames whose status is "down" (case-insensitive), in order. If the request fails for any requests-related reason, or the body is not valid JSON, return an empty list.',
  instr:'Combine what you learned: timeouts, raise_for_status and exception handling.',
  model:'import requests\n\ndef down_devices(base_url):\n    try:\n        r = requests.get(base_url + "/api/devices", timeout=10)\n        r.raise_for_status()\n        devices = r.json()\n    except (requests.exceptions.RequestException, ValueError):\n        return []\n    return [d["hostname"] for d in devices\n            if isinstance(d, dict) and d.get("hostname") and str(d.get("status", "")).lower() == "down"]',
  rubric:'Timeout on the call, raise_for_status, catches RequestException and ValueError (bad JSON), filters case-insensitively, returns an empty list on failure.',
  tests:[
   T(['https://ok.example'],['sw2','r1']),
   T(['https://err500.example'],[]),
   T(['https://slow.example'],[]),
   T(['https://badjson.example'],[]),
   T(['https://nowhere.example'],[])
  ]}
];
PY_TICKETS_2.forEach(t=>{if(t.setup===null)t.setup=PY_REQUESTS_STUB;else delete t.setup});
PY_TICKETS.push(...PY_TICKETS_2);
for(let i=CODE_BANK.length-1;i>=0;i--)if(CODE_BANK[i].cl==='python')CODE_BANK.splice(i,1);
for(let i=WRITE_BANK.length-1;i>=0;i--)if(WRITE_BANK[i].code&&WRITE_BANK[i].cl==='python')WRITE_BANK.splice(i,1);
CODE_BANK.push(...PY_TICKETS);WRITE_BANK.push(...PY_TICKETS);

DRILL_MODES.push('helpdesk','interview');

const EXAM_TRACKS=()=>Object.keys(TRACK_META).filter(k=>TRACK_META[k].exam);
function allocByWeight(doms,count){
  const tot=doms.reduce((a,d)=>a+d.w,0),raw=doms.map(d=>count*d.w/tot),base=raw.map(Math.floor);
  let left=count-base.reduce((a,b)=>a+b,0);
  raw.map((r,i)=>[r-Math.floor(r),i]).sort((a,b)=>b[0]-a[0]).forEach(([_,i])=>{if(left>0){base[i]++;left--}});
  return base;
}
