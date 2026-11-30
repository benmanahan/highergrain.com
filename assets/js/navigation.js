document.querySelectorAll('.mobile-nav nav a').forEach((link) => {
  link.addEventListener('click', () => {
    const menu = link.closest('details');
    if (menu) menu.open = false;
  });
});

const copyEmailButton = document.querySelector('[data-copy-email]');
const copyStatus = document.querySelector('.copy-status');

if (copyEmailButton && copyStatus) {
  copyEmailButton.addEventListener('click', async () => {
    const email = copyEmailButton.dataset.copyEmail;
    try {
      if (!navigator.clipboard?.writeText) throw new Error('Clipboard API unavailable');
      await navigator.clipboard.writeText(email);
      copyStatus.textContent = 'Copied!';
    } catch {
      const temporaryField = document.createElement('textarea');
      temporaryField.value = email;
      temporaryField.style.position = 'fixed';
      temporaryField.style.opacity = '0';
      document.body.appendChild(temporaryField);
      temporaryField.select();
      let copied = false;
      try { copied = document.execCommand('copy'); } catch { /* Clipboard access can be blocked. */ }
      temporaryField.remove();
      copyStatus.textContent = copied ? 'Copied!' : 'Select the email to copy it.';
    }
  });
}
