// loader
const showLoad = document.querySelector('.main-loader');

window.addEventListener('load',()=>{
    setTimeout(()=>{
        showLoad.classList.add('disappear');
    },2000)
})

