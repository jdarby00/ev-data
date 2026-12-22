// Match Center's service worker (22 Dec 2026): it only shows phone alerts and opens the app when one is tapped.
// It keeps no copy of any page: the app's own freshness check (version.json) stays in charge.
self.addEventListener('install', function(){ self.skipWaiting(); });
self.addEventListener('activate', function(e){ e.waitUntil(self.clients.claim()); });
self.addEventListener('push', function(e){
  var m = {};
  try { m = e.data ? e.data.json() : {}; } catch (x) { m = {}; }
  if (self.navigator && self.navigator.setAppBadge) self.navigator.setAppBadge(1).catch(function(){});   // the red dot on the icon, until he opens the app
  // always show something: iOS turns alerts off for an app that gets a push and shows nothing
  e.waitUntil(self.registration.showNotification(String(m.title || 'Match Center'), {
    body: String(m.body || 'Something changed on your card. Tap to see it.'), icon: 'icon-512.png' }));
});
self.addEventListener('notificationclick', function(e){
  e.notification.close();
  var url = new URL('./?t=' + Date.now(), self.registration.scope).href;
  e.waitUntil(self.clients.matchAll({type: 'window', includeUncontrolled: true}).then(function(cs){
    var c = cs.filter(function(x){ return x.url.indexOf(self.registration.scope) === 0; })[0];
    if (!c) return self.clients.openWindow(url);
    return c.focus().then(function(w){ return (w || c).navigate(url); }).catch(function(){ return self.clients.openWindow(url); });
  }));
});
