/* Runs in <head>, before the page paints. If this is the native app and app lock is on, mark the page locked so the first frame never shows
   private content. js/34-native-features.js removes the mark after a successful unlock (or if the lock cannot be used). */
(function(){try{var C=window.Capacitor;if(C&&typeof C.isNativePlatform==='function'&&C.isNativePlatform()&&localStorage.getItem('certTerminalLock')==='1')document.documentElement.setAttribute('data-locked','1')}catch(e){}})();
