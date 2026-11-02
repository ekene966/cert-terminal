'use strict';
/* 33-native: thin layer for the Capacitor (Android/iOS) wrapper. Everything here is a no-op on the plain web.
   No bundler: native plugins are reached through window.Capacitor.Plugins, which Capacitor injects. */
Object.assign(app,{
  isNative(){try{return !!(window.Capacitor&&typeof window.Capacitor.isNativePlatform==='function'&&window.Capacitor.isNativePlatform())}catch(e){return false}},
  nativePlugin(n){try{return window.Capacitor&&window.Capacitor.Plugins&&window.Capacitor.Plugins[n]||null}catch(e){return null}},
  /* Android's WebView ignores <a download> for blobs, so on native we write the file to the app cache and open the share sheet
     (Save to Drive, Files, email...). Returns true when the user was handed the file. */
  async nativeSave(name,text,type){
    const FS=this.nativePlugin('Filesystem'),SH=this.nativePlugin('Share');
    if(!FS||!SH){toast('Saving files needs the Filesystem and Share plugins in this build.','red');return false}
    try{
      const safe=String(name||'file.txt').replace(/[^\w.\-]+/g,'_').slice(0,80);
      const r=await FS.writeFile({path:safe,data:String(text),directory:'CACHE',encoding:'utf8'});
      await SH.share({title:safe,url:r.uri,dialogTitle:'Save or share '+safe});
      return true;
    }catch(e){
      const m=String(e&&e.message||e);
      if(!/cancel|dismiss/i.test(m))toast('Could not save the file: '+m.slice(0,80),'red');
      return false;
    }
  }
});
