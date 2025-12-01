function postTo(url){
  fetch(url, {method:'POST', headers:{'X-CSRFToken': getCookie('csrftoken')}})
    .then(()=>location.reload())
}
function getCookie(name){ let v=document.cookie.match('(^|;) ?'+name+'=([^;]*)(;|$)'); return v? v[2]: null }


const menuIcon=document.getElementById("menu-icon");
const navMenu=document.getElementById("menu");

menuIcon.addEventListener("click",() => {
    if(navMenu.className == "hidden"){
        navMenu.classList.remove("hidden");
    }
    else{navMenu.classList.add("hidden");}
});