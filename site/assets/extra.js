(function(){var chips=[].slice.call(document.querySelectorAll('.chip')),cards=[].slice.call(document.querySelectorAll('#reflist .refc'));
function pick(f){chips.forEach(function(c){var on=c.getAttribute('data-f')===f;c.classList.toggle('on',on);c.setAttribute('aria-pressed',on?'true':'false')});cards.forEach(function(c){c.hidden=!(f==='all'||(' '+c.getAttribute('data-p')+' ').indexOf(' '+f+' ')>=0)})}
chips.forEach(function(c){c.addEventListener('click',function(){pick(c.getAttribute('data-f'))})});
var h=location.hash.slice(1);if(h&&chips.some(function(c){return c.getAttribute('data-f')===h}))pick(h)})();
