document.addEventListener('DOMContentLoaded', () => {
    const burguer = document.querySelector('.burger');
    const navlinks = document.querySelector('.nav-links');

    burguer.addEventListener('click', () => {
        navlinks.classList.toggle('nav-active');
    });


    document.getElementById('donation-form').addEventListener('submit', function(event) {
        event.preventDefault();

        const donationForm = this;
        const submitButton = donationForm.querySelector('button[type="submit"]');

        if (submitButton) {
            submitButton.classList.add('loading');
        }

        const formdata = new FormData(this);
        fetch('/send_email', {
            method: 'POST',
            body: formdata
        })
        .then(response => response.text())
        .then(data => {
            showflashmessage("¡Gracias por tu donación!");
            this.reset();
            if (submitButton) {
                submitButton.classList.remove('loading');
            }
        })
        .catch(error => {
            showflashmessage("Ocurrió un error. Por favor, inténtalo de nuevo.");
            if (submitButton) {
                submitButton.classList.remove('loading');
            }
        });
    });

    function showflashmessage(message) {
        const flashMessage = document.createElement('div');
        flashMessage.className = 'flash-message';
        flashMessage.textContent = message;
        document.body.appendChild(flashMessage);

        setTimeout(() => {
            flashMessage.remove();
        }, 3000);
    }
});