/* Task Management Application */
/* Developed by TrackLuupO */

// static/js/script.js
document.addEventListener('DOMContentLoaded', () => {
    // Auto-dismiss flash messages after 3.5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.transition = 'opacity 0.5s ease';
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 500);
        }, 3500);
    });

    // Manual close for flash messages
    document.querySelectorAll('.close-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const alert = e.target.closest('.alert');
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 300);
        });
    });
});

// Global function for delete confirmation
function confirmDelete(event) {
    if (!confirm('Are you sure you want to delete this task? This action cannot be undone.')) {
        event.preventDefault();
    }
}
