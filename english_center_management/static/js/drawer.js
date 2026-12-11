/**
 * Fluid Detail Drawer & Pointer Gesture Controller
 * Implements symmetric right-edge enter/exit, 1:1 pointer tracking,
 * rubber-band boundary resistance, and Apple exponential velocity projection.
 */
(function () {
    const overlay = document.getElementById('detailDrawerOverlay');
    const panel = document.getElementById('detailDrawerPanel');
    const titleEl = document.getElementById('drawerTitle');
    const subtitleEl = document.getElementById('drawerSubtitle');
    const bodyEl = document.getElementById('drawerBody');
    const closeBtn = document.getElementById('drawerCloseBtn');

    if (!overlay || !panel || !titleEl || !bodyEl) return;

    const prefersReducedMotion = () =>
        window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    let lastTriggerEl = null;
    let activeAnimation = null;

    function openDrawer({ title, subtitle, html, triggerEl }) {
        lastTriggerEl = triggerEl || document.activeElement;
        titleEl.textContent = title || 'Chi tiết';
        if (subtitleEl) {
            subtitleEl.textContent = subtitle || '';
            subtitleEl.style.display = subtitle ? 'block' : 'none';
        }
        bodyEl.innerHTML = html || '';

        if (activeAnimation) {
            activeAnimation.cancel();
            activeAnimation = null;
        }
        panel.style.transform = '';
        overlay.classList.add('open');
        overlay.setAttribute('aria-hidden', 'false');
        if (closeBtn) closeBtn.focus();
    }

    function closeDrawer() {
        if (activeAnimation) {
            activeAnimation.cancel();
            activeAnimation = null;
        }
        panel.style.transform = '';
        overlay.classList.remove('open');
        overlay.setAttribute('aria-hidden', 'true');
        if (lastTriggerEl && typeof lastTriggerEl.focus === 'function') {
            lastTriggerEl.focus();
        }
    }

    // Apple rubber-band resistance for dragging left past X = 0
    function rubberband(overshoot, dimension, constant = 0.55) {
        return (overshoot * dimension * constant) / (dimension + constant * Math.abs(overshoot));
    }

    // Apple exponential momentum projection
    function project(velocityPxPerSec, decelerationRate = 0.998) {
        return ((velocityPxPerSec / 1000) * decelerationRate) / (1 - decelerationRate);
    }

    // 1:1 Pointer Drag-to-Dismiss horizontally to the right
    let isDragging = false;
    let activePointerId = null;
    let startX = 0;
    let startY = 0;
    let committedHorizontal = false;
    let currentTranslateX = 0;
    let velocitySamples = [];

    panel.addEventListener('pointerdown', (e) => {
        if (prefersReducedMotion()) return;
        if (e.target.closest('button, a, input, select, textarea')) return;
        if (isDragging) return; // multi-touch protection

        // Interrupt any running settle animation from current on-screen transform
        if (activeAnimation) {
            const matrix = new DOMMatrixReadOnly(getComputedStyle(panel).transform);
            currentTranslateX = matrix.m41 || 0;
            activeAnimation.cancel();
            activeAnimation = null;
            panel.style.transform = `translateX(${currentTranslateX}px)`;
        } else {
            currentTranslateX = 0;
        }

        activePointerId = e.pointerId;
        startX = e.clientX - currentTranslateX;
        startY = e.clientY;
        committedHorizontal = false;
        isDragging = true;
        velocitySamples = [{ x: e.clientX, t: performance.now() }];
    });

    panel.addEventListener('pointermove', (e) => {
        if (!isDragging || e.pointerId !== activePointerId) return;

        const dx = e.clientX - startX;
        const dy = e.clientY - startY;

        if (!committedHorizontal) {
            if (Math.abs(dx) < 10 && Math.abs(dy) < 10) return;
            if (Math.abs(dy) > Math.abs(dx)) {
                isDragging = false;
                return;
            }
            committedHorizontal = true;
            panel.setPointerCapture(e.pointerId);
            panel.classList.add('is-dragging');
        }

        const panelWidth = panel.getBoundingClientRect().width || 440;
        currentTranslateX = dx < 0 ? -rubberband(-dx, panelWidth) : dx;
        panel.style.transform = `translateX(${currentTranslateX}px)`;

        const now = performance.now();
        velocitySamples.push({ x: e.clientX, t: now });
        if (velocitySamples.length > 5) velocitySamples.shift();
    });

    function endDrag(e) {
        if (!isDragging || e.pointerId !== activePointerId) return;
        isDragging = false;
        panel.classList.remove('is-dragging');
        if (panel.hasPointerCapture && panel.hasPointerCapture(e.pointerId)) {
            panel.releasePointerCapture(e.pointerId);
        }

        if (!committedHorizontal) return;

        let velocity = 0;
        if (velocitySamples.length >= 2) {
            const first = velocitySamples[0];
            const last = velocitySamples[velocitySamples.length - 1];
            const dt = (last.t - first.t) / 1000;
            if (dt > 0) velocity = (last.x - first.x) / dt;
        }

        const panelWidth = panel.getBoundingClientRect().width || 440;
        const projected = currentTranslateX + project(velocity, 0.996);
        const shouldDismiss = projected > panelWidth * 0.42 || currentTranslateX > panelWidth * 0.45;

        if (shouldDismiss) {
            activeAnimation = panel.animate(
                [
                    { transform: `translateX(${currentTranslateX}px)` },
                    { transform: `translateX(${panelWidth}px)` }
                ],
                { duration: 260, easing: 'cubic-bezier(0.32, 0.72, 0, 1)', fill: 'forwards' }
            );
            activeAnimation.onfinish = () => {
                activeAnimation = null;
                closeDrawer();
            };
        } else {
            activeAnimation = panel.animate(
                [
                    { transform: `translateX(${currentTranslateX}px)` },
                    { transform: 'translateX(0px)' }
                ],
                { duration: 300, easing: 'cubic-bezier(0.23, 1, 0.32, 1)', fill: 'forwards' }
            );
            activeAnimation.onfinish = () => {
                activeAnimation = null;
                panel.style.transform = '';
            };
        }
    }

    panel.addEventListener('pointerup', endDrag);
    panel.addEventListener('pointercancel', endDrag);

    if (closeBtn) closeBtn.addEventListener('click', closeDrawer);
    overlay.addEventListener('click', (e) => {
        if (e.target === overlay) closeDrawer();
    });
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && overlay.classList.contains('open')) {
            closeDrawer();
        }
    });

    // Global helper for page templates
    window.CenterDrawer = { open: openDrawer, close: closeDrawer };

    // Escape HTML safely when building drawer details
    window.escapeHtml = function (str) {
        return String(str ?? '')
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/"/g, '&quot;')
            .replace(/'/g, '&#39;');
    };
})();
