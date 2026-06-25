// AgroSoft - SPA Navigation
document.addEventListener('DOMContentLoaded', function() {
    console.log('🌾 AgroSoft - Sistema de Gestión Agrícola');
    
    // SPA Navigation
    const links = document.querySelectorAll('a[data-spa]');
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            const url = this.getAttribute('href');
            if (url && !url.startsWith('http')) {
                e.preventDefault();
                cargarContenido(url);
                window.history.pushState({url: url}, '', url);
            }
        });
    });
});

function cargarContenido(url) {
    fetch(url, {
        headers: {
            'X-Requested-With': 'XMLHttpRequest'
        }
    })
    .then(response => response.text())
    .then(html => {
        const parser = new DOMParser();
        const doc = parser.parseFromString(html, 'text/html');
        const nuevoContenido = doc.getElementById('main-content').innerHTML;
        document.getElementById('main-content').innerHTML = nuevoContenido;
    })
    .catch(error => {
        console.error('Error:', error);
    });
}
