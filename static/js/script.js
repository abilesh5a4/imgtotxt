// Minimal typewriter effect for extracted text
document.addEventListener('DOMContentLoaded', () => {
    const textEl = document.getElementById('typed-text');
    const cursor = document.querySelector('.typewriter-cursor');

    if (!textEl || !cursor) return;

    const fullText = textEl.textContent.trim();

    // Skip animation for empty / error messages
    if (!fullText ||
        fullText.includes('No readable') ||
        fullText.includes('error') ||
        fullText.includes('Error')) {
        cursor.style.display = 'none';
        return;
    }

    textEl.textContent = '';
    cursor.style.display = 'inline';

    let i = 0;
    const speed = 38; // ms per character

    function type() {
        if (i < fullText.length) {
            textEl.textContent += fullText.charAt(i);
            i++;
            setTimeout(type, speed);
        } else {
            cursor.style.animation = 'none';
            cursor.style.opacity = '0';
        }
    }

    // Small delay before starting
    setTimeout(type, 700);
});