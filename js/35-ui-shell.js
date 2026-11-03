'use strict';
/* 35-ui-shell: the large-title shell and the icon set used by the redesigned screens.
   Icons are inline SVG (24x24, 1.8 stroke, currentColor) in the style of system symbols. No external assets. */
const UI_TITLES={dash:'Today',cov:'Progress',library:'Library',tutor:'Tutor',settings:'Settings',session:'Session',results:'Results'};
const UI_ICONS={
  refresh:'<path d="M20 12a8 8 0 1 1-2.4-5.7"/><path d="M20 4v5h-5"/>',
  flame:'<path d="M12 3c1 3.5 5 5 5 10a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5.2 1.3.8 2.1 1.8 2.5C11 8.8 11.3 5.5 12 3z"/>',
  bolt:'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
  check:'<circle cx="12" cy="12" r="9"/><path d="m8 12.5 2.7 2.7L16 9.5"/>',
  timer:'<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 1.5M9 2h6"/>',
  terminal:'<path d="m5 8 4 4-4 4M12 16h7"/>',
  alert:'<path d="M12 3 3 19h18z"/><path d="M12 10v4M12 17v.1"/>',
  puzzle:'<rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><rect x="13" y="13" width="7" height="7" rx="2"/>',
  headset:'<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="2"/><rect x="17" y="14" width="4" height="6" rx="2"/>',
  mic:'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
  network:'<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="19" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M12 7.5v4M12 11.5H5v5M12 11.5h7v5"/>',
  port:'<rect x="3" y="8" width="18" height="9" rx="2"/><path d="M7 12v2M11 12v2M15 12v2"/>',
  trophy:'<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 6H5v1a3 3 0 0 0 3 3M16 6h3v1a3 3 0 0 1-3 3M12 13v4M8 20h8"/>',
  book:'<path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5"/>',
  game:'<rect x="3" y="7" width="18" height="11" rx="4"/><path d="M8 10v5M5.5 12.5h5M15.5 11.5v.1M18 13.5v.1"/>',
  flask:'<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/>',
  target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.5"/><path d="M12 12h.1"/>'
};
function ic(n,cls){return'<svg class="'+(cls||'sym')+'" viewBox="0 0 24 24" aria-hidden="true">'+(UI_ICONS[n]||'')+'</svg>'}
Object.assign(app,{
  /* title and chrome for the screen being shown; session and results run full-bleed with no large title */
  uiView(id){
    document.body.dataset.view=id;
    const h=$('lt-h');if(h)h.textContent=UI_TITLES[id]||'';
  }
});
