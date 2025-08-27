

const container = document.getElementById('container');
const showRegister = document.getElementById('showRegister');
const showLogin = document.getElementById('showLogin');

const loginForm = document.getElementById('loginForm');
const mensaje = document.getElementById('mensaje');

const registerForm = document.getElementById('registerForm');
const mensajeRegister = document.getElementById('mensajeRegister');

// Panel deslizante
showRegister.addEventListener('click', () => {
    container.classList.add("right-panel-active");
    mensaje.textContent = '';
    mensajeRegister.textContent = '';
});

showLogin.addEventListener('click', () => {
    container.classList.remove("right-panel-active");
    mensaje.textContent = '';
    mensajeRegister.textContent = '';
});

// Mostrar contraseña
document.getElementById('mostrarRegistro').addEventListener('change', function() {
    const tipo = this.checked ? 'text' : 'password';
    document.getElementById('claveRegistro').type = tipo;
    document.getElementById('claveRegistro2').type = tipo;
});
document.getElementById('mostrarLogin').addEventListener('change', function() {
    document.getElementById('claveLogin').type = this.checked ? 'text' : 'password';
});

// Login
loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const formData = new FormData(loginForm);
    const data = { usuario: formData.get('usuario'), clave: formData.get('clave') };
    try {
        const response = await fetch('/api/login', {
            method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(data)
        });
        const result = await response.json();
        if(result.success) window.location.href='/menu';
        else { mensaje.style.color='red'; mensaje.textContent=result.message||'Usuario o contraseña incorrectos'; }
    } catch(error) { mensaje.style.color='red'; mensaje.textContent='Error al conectar con el servidor'; console.error(error); }
});

// Registro
// Registro
registerForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const formData = new FormData(registerForm);
    const data = {
        nombre: formData.get('nombre'),
        apellido: formData.get('apellido'),
        usuario: formData.get('usuario'),
        clave: formData.get('clave'),
        clave2: formData.get('clave2'),
        correo: formData.get('correo')
    };

    // Validar que las contraseñas coincidan
    if(data.clave !== data.clave2){
        mensajeRegister.style.color = 'red';
        mensajeRegister.textContent = 'Las contraseñas no coinciden';
        return;
    }

    try {
        const response = await fetch('/api/registro', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if(result.success) {
            mensajeRegister.style.color = 'green';
            mensajeRegister.textContent = 'Usuario registrado correctamente!';
            // Deslizar automáticamente a login
            setTimeout(() => container.classList.remove("right-panel-active"), 1000);
        } else {
            mensajeRegister.style.color = 'red';
            mensajeRegister.textContent = result.message || 'Error al registrar el usuario';
        }
    } catch(error) {
        mensajeRegister.style.color = 'red';
        mensajeRegister.textContent = 'Error al conectar con el servidor';
        console.error(error);
    }
});
