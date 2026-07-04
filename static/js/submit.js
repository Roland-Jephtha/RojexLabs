function getCookie(name) {
  const v = document.cookie.match('(^|;)\\s*' + name + '\\s*=\\s*([^;]+)');
  return v ? v.pop() : '';
}

document.addEventListener('DOMContentLoaded', function () {
  const form   = document.getElementById('contact-form');
  const btn    = document.getElementById('submit-btn');
  const errDiv = document.getElementById('form-error');
  const modal  = document.getElementById('success-modal');

  if (!form) return;

  form.addEventListener('submit', async function (e) {
    e.preventDefault();

    const first_name = form.querySelector('[name="first_name"]').value.trim();
    const last_name  = form.querySelector('[name="last_name"]').value.trim();
    const email      = form.querySelector('[name="email"]').value.trim();
    const message    = form.querySelector('[name="message"]').value.trim();

    if (!first_name || !last_name || !email || !message) {
      errDiv.style.display = 'block';
      errDiv.textContent   = 'Please fill in all required fields before submitting.';
      return;
    }
    errDiv.style.display = 'none';

    const payload = {
      first_name,
      last_name,
      email,
      phone:   form.querySelector('[name="phone"]').value.trim(),
      company: form.querySelector('[name="company"]').value.trim(),
      service: form.querySelector('[name="service"]').value,
      budget:  form.querySelector('[name="budget"]').value,
      message,
    };

    btn.disabled    = true;
    btn.textContent = 'Sending…';

    try {
      const res = await fetch('/api/contact/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': getCookie('csrftoken'),
        },
        body: JSON.stringify(payload),
      });

      const data = await res.json();

      if (res.ok && data.ok) {
        form.reset();
        modal.style.display = 'flex';
      } else {
        errDiv.style.display = 'block';
        errDiv.textContent   = data.error || 'Something went wrong. Please try again.';
      }
    } catch (err) {
      errDiv.style.display = 'block';
      errDiv.textContent   = 'Network error — please check your connection and try again.';
    } finally {
      btn.disabled    = false;
      btn.textContent = 'Send Message →';
    }
  });
});
