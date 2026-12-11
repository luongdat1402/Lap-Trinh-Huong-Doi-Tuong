/**
 * Multi-role UI Controller:
 * - Syncs Display Preferences (Font Size, Theme, Language) via localStorage
 * - Controls Top-right Login/User Popover & Modals
 * - Handles Guest Trial Lesson XP & Enrollment Copy helpers
 */
(function () {
    const PREF_KEY = 'ec_display_prefs_v1';
    const XP_KEY = 'ec_guest_trial_xp_v1';

    const TRANSLATIONS = {
        vi: {
            brand_sub_student: 'Cổng Học viên',
            brand_sub_teacher: 'Cổng Giảng viên',
            brand_sub_admin: 'Cổng Quản trị viên',
            brand_sub_guest: 'Học tiếng Anh theo lộ trình',
            nav_sign_in_btn: 'Đăng nhập ⌄',
            popover_guest_title: 'Tiến độ chưa được lưu',
            popover_guest_desc: 'Tài khoản khách chỉ học được bài đầu tiên.',
            popover_no_account: 'Chưa có tài khoản?',
            popover_register_hint: 'Đăng ký nhanh để lưu XP vào Hạt giống tiến độ và kết nối giảng viên.',
            btn_login: 'Đăng nhập',
            btn_register: 'Đăng ký',
            display_label: 'HIỂN THỊ',
            font_size_label: 'Cỡ chữ',
            size_sm: 'Nhỏ',
            size_md: 'Vừa',
            size_lg: 'Lớn',
            theme_label: 'Giao diện',
            theme_light: 'Sáng',
            theme_dark: 'Tối',
            theme_system: 'Theo máy',
            lang_label: 'Ngôn ngữ',
            btn_broadcast: 'Phát thông báo',
            search_student_ph: 'Tìm nhanh học viên...',
            menu_student_profile: 'Hồ sơ học tập',
            menu_account_settings: 'Cài đặt tài khoản',
            menu_admin_curriculum: 'Ngân hàng Đề & Khóa học',
            menu_admin_teachers: 'Quỹ lương & Giảng viên',
            menu_teacher_observer: 'Nhật ký Observer',
            menu_teacher_materials: 'Kho Tài liệu & Bài tập',
            btn_logout: 'Đăng xuất',
            modal_close: 'Đóng',
            login_modal_title: 'Đăng nhập EC English Center',
            login_username_label: 'Tên đăng nhập / Email / Mã HV',
            password_label: 'Mật khẩu',
            password_placeholder_demo: 'Mật khẩu mẫu: 123',
            login_no_account: 'Chưa có tài khoản?',
            login_register_new: 'Đăng ký học viên mới',
            reg_modal_title: 'Đăng ký Tài khoản Học viên',
            reg_modal_desc: 'Hệ thống tự động tạo mã học viên, bảo toàn XP học thử của bạn và mở khóa ngay khu vực Tự luyện.',
            reg_name_label: 'Họ và tên',
            reg_name_ph: 'VD: Nguyễn Minh Anh',
            reg_email_label: 'Email',
            reg_phone_label: 'Số điện thoại',
            reg_course_label: 'Khóa học muốn đăng ký xếp lớp (tùy chọn)',
            reg_course_none: '-- Chỉ tự luyện trước, chưa chọn lớp --',
            reg_submit: 'Hoàn tất đăng ký & Vào học ngay',
            demo_label: 'Demo:',
            demo_guest: 'Khách',
            demo_student: 'Học viên',
            demo_teacher: 'Giảng viên',
            demo_admin: 'Admin',
            hero_eyebrow: 'EC English Center · Nền tảng Luyện thi & Quản lý Lớp học',
            hero_stat_grammar: 'Bài Grammar',
            hero_stat_vocab: 'Bài Vocabulary',
            hero_stat_cefr: 'Chuẩn A1 - C2',
            hero_stat_pathways: 'Lộ trình thực chiến',
            hero_btn_trial: 'Học thử bài đầu tiên',
            hero_btn_register: 'Đăng ký tài khoản miễn phí',
            hero_visual_title: 'Hành trình chinh phục mục tiêu',
            hero_stage_1: 'Chặng 1 · Foundation Grammar',
            hero_stage_1_badge: 'Mở học thử',
            hero_stage_2: 'Chặng 2 · IELTS Intensive 6.5+',
            hero_stage_2_meta: '24 tuần · Offline / Online',
            hero_stage_3: 'Chặng 3 · TOEIC Target 750+',
            hero_stage_3_meta: 'Chứng chỉ đầu ra',
            seed_title: 'Hạt giống tiến độ (Chế độ Khách)',
            seed_desc: 'Mỗi bài hoàn thành bổ sung XP cho cây. Cây lớn dần theo tiến độ của toàn bộ khóa học.',
            seed_progress_lbl: 'Tiến độ tạm thời',
            seed_hint: 'Đăng ký để lưu vĩnh viễn điểm XP này vào hồ sơ học viên.',
            roadmap_title: 'Lộ trình học tập theo chặng',
            roadmap_sub: 'Khách có thể học thử bài mở đầu; các chặng chuyên sâu mở khóa ngay sau khi đăng ký.',
            stage1_badge: 'Chặng 1 · Mở học thử',
            stage1_desc: 'Củng cố thì động từ, câu điều kiện, từ loại và phát âm nền tảng CEFR A2 - B1.',
            stage1_btn: 'Mở bài học thử (+25 XP)',
            stage2_badge: 'Chặng 2 · Khóa học chính thức',
            stage2_desc: 'Chiến lược 4 kỹ năng chuyên sâu cùng Mr. David Miller, theo dõi chuyên cần và bài tập chấm điểm trực tiếp.',
            stage3_badge: 'Chặng 3 · Khóa học chính thức',
            stage3_desc: 'Luyện đề Listening & Reading Part 5-7 cường độ cao cùng Ms. Sarah Nguyen.',
            stage_unlock_btn: 'Đăng ký để mở khóa',
            trial_title: 'Học thử Bài đầu tiên (Grammar Checkpoint)',
            trial_desc: 'Hoàn thành nhanh câu hỏi mẫu bên dưới để cộng XP vào Hạt giống tiến độ của bạn.',
            trial_submit: 'Kiểm tra đáp án & Nhận XP',
            featured_title: 'Kho Tài liệu & Khóa học nổi bật',
            featured_badge: 'Mẫu tham khảo',
            about_title: 'Đồng bộ tức thời với Giảng viên',
            about_desc: 'Khi trở thành học viên chính thức, mọi thông báo đổi lịch dạy, tài liệu buổi học Online và bài tập mới từ giảng viên sẽ tự động đồng bộ vào hộp thư và thời khóa biểu của bạn.',
            about_btn_reg: 'Tạo tài khoản ngay',
            about_btn_login: 'Đã có tài khoản? Đăng nhập',
            pw_show: 'Hiện mật khẩu',
            pw_hide: 'Ẩn mật khẩu'
        },
        en: {
            brand_sub_student: 'Student Portal',
            brand_sub_teacher: 'Teacher Portal',
            brand_sub_admin: 'Admin Portal',
            brand_sub_guest: 'Stage-based English Learning',
            nav_sign_in_btn: 'Sign in ⌄',
            popover_guest_title: 'Progress not saved',
            popover_guest_desc: 'Guest accounts can only access the first lesson.',
            popover_no_account: "Don't have an account?",
            popover_register_hint: 'Sign up quickly to save XP to your Progress Seed and connect with teachers.',
            btn_login: 'Sign in',
            btn_register: 'Sign up',
            display_label: 'DISPLAY',
            font_size_label: 'Font size',
            size_sm: 'Small',
            size_md: 'Medium',
            size_lg: 'Large',
            theme_label: 'Theme',
            theme_light: 'Light',
            theme_dark: 'Dark',
            theme_system: 'System',
            lang_label: 'Language',
            btn_broadcast: 'Broadcast',
            search_student_ph: 'Quick search student...',
            menu_student_profile: 'Learning Profile',
            menu_account_settings: 'Account Settings',
            menu_admin_curriculum: 'Question Bank & Courses',
            menu_admin_teachers: 'Payroll & Teachers',
            menu_teacher_observer: 'Observer Log',
            menu_teacher_materials: 'Materials & Assignments',
            btn_logout: 'Sign out',
            modal_close: 'Close',
            login_modal_title: 'Sign in to EC English Center',
            login_username_label: 'Username / Email / Student ID',
            password_label: 'Password',
            password_placeholder_demo: 'Demo password: 123',
            login_no_account: "Don't have an account?",
            login_register_new: 'Register new student',
            reg_modal_title: 'Register Student Account',
            reg_modal_desc: 'Automatically generates your student ID, preserves your trial XP, and unlocks Practice mode.',
            reg_name_label: 'Full name',
            reg_name_ph: 'e.g. Nguyen Minh Anh',
            reg_email_label: 'Email',
            reg_phone_label: 'Phone number',
            reg_course_label: 'Desired course for enrollment (optional)',
            reg_course_none: '-- Self-practice first, no class yet --',
            reg_submit: 'Complete Registration & Start Learning',
            demo_label: 'Demo:',
            demo_guest: 'Guest',
            demo_student: 'Student',
            demo_teacher: 'Teacher',
            demo_admin: 'Admin',
            hero_eyebrow: 'EC English Center · Exam Prep & Class Management Platform',
            hero_stat_grammar: 'Grammar lessons',
            hero_stat_vocab: 'Vocabulary lessons',
            hero_stat_cefr: 'CEFR A1 - C2',
            hero_stat_pathways: 'Practical pathways',
            hero_btn_trial: 'Try first lesson',
            hero_btn_register: 'Sign up for free',
            hero_visual_title: 'Your Goal Mastery Journey',
            hero_stage_1: 'Stage 1 · Foundation Grammar',
            hero_stage_1_badge: 'Free trial',
            hero_stage_2: 'Stage 2 · IELTS Intensive 6.5+',
            hero_stage_2_meta: '24 weeks · Offline / Online',
            hero_stage_3: 'Stage 3 · TOEIC Target 750+',
            hero_stage_3_meta: 'Exit certification',
            seed_title: 'Progress Seed (Guest Mode)',
            seed_desc: 'Each completed lesson adds XP to your seed. The tree grows with your progress across the course.',
            seed_progress_lbl: 'Temporary progress',
            seed_hint: 'Sign up to permanently save this XP to your student profile.',
            roadmap_title: 'Stage-by-Stage Learning Roadmap',
            roadmap_sub: 'Guests can try the opening lesson; advanced stages unlock immediately after registration.',
            stage1_badge: 'Stage 1 · Free trial',
            stage1_desc: 'Master verb tenses, conditionals, parts of speech, and CEFR A2 - B1 pronunciation.',
            stage1_btn: 'Open trial lesson (+25 XP)',
            stage2_badge: 'Stage 2 · Official Course',
            stage2_desc: 'Intensive 4-skill strategies with Mr. David Miller, attendance tracking, and graded assignments.',
            stage3_badge: 'Stage 3 · Official Course',
            stage3_desc: 'High-intensity Listening & Reading Part 5-7 practice with Ms. Sarah Nguyen.',
            stage_unlock_btn: 'Sign up to unlock',
            trial_title: 'First Lesson Trial (Grammar Checkpoint)',
            trial_desc: 'Complete the sample questions below to add XP to your Progress Seed.',
            trial_submit: 'Check answers & Earn XP',
            featured_title: 'Featured Materials & Courses',
            featured_badge: 'Sample',
            about_title: 'Real-time Sync with Teachers',
            about_desc: 'Once enrolled, all schedule updates, online lesson materials, and new assignments sync automatically to your inbox and timetable.',
            about_btn_reg: 'Create account now',
            about_btn_login: 'Already have an account? Sign in',
            pw_show: 'Show password',
            pw_hide: 'Hide password'
        }
    };

    window.EC_TRANSLATIONS = TRANSLATIONS;

    function applyLanguage(lang) {
        const dict = TRANSLATIONS[lang] || TRANSLATIONS.vi;
        window.EC_CURRENT_LANG = lang;
        document.documentElement.setAttribute('data-lang', lang);
        document.documentElement.lang = lang;

        document.querySelectorAll('[data-i18n]').forEach((el) => {
            const key = el.getAttribute('data-i18n');
            if (dict[key] !== undefined) {
                el.textContent = dict[key];
            }
        });

        document.querySelectorAll('[data-i18n-placeholder]').forEach((el) => {
            const key = el.getAttribute('data-i18n-placeholder');
            if (dict[key] !== undefined) {
                el.setAttribute('placeholder', dict[key]);
            }
        });

        document.querySelectorAll('[data-i18n-aria]').forEach((el) => {
            const key = el.getAttribute('data-i18n-aria');
            if (dict[key] !== undefined) {
                el.setAttribute('aria-label', dict[key]);
            }
        });

        document.querySelectorAll('[data-i18n-en]').forEach((el) => {
            if (!el.dataset.i18nVi) {
                el.dataset.i18nVi = el.textContent;
            }
            el.textContent = lang === 'en' ? el.dataset.i18nEn : el.dataset.i18nVi;
        });
    }

    window.applyLanguage = applyLanguage;

    function getPrefs() {
        try {
            return JSON.parse(localStorage.getItem(PREF_KEY) || '{}');
        } catch {
            return {};
        }
    }

    function applyPrefs(prefs) {
        const size = prefs.fontSize || 'md';
        const theme = prefs.theme || 'light';
        const lang = prefs.lang || 'vi';

        document.documentElement.setAttribute('data-font-size', size);

        let resolvedTheme = theme;
        if (theme === 'system') {
            resolvedTheme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
        }
        document.documentElement.setAttribute('data-theme', resolvedTheme);
        applyLanguage(lang);

        document.querySelectorAll('[data-pref-group]').forEach((group) => {
            const key = group.getAttribute('data-pref-group');
            const val = prefs[key] || (key === 'fontSize' ? 'md' : key === 'theme' ? 'light' : 'vi');
            group.querySelectorAll('[data-pref-val]').forEach((btn) => {
                btn.classList.toggle('active', btn.getAttribute('data-pref-val') === val);
            });
        });
    }

    const currentPrefs = getPrefs();
    applyPrefs(currentPrefs);

    document.addEventListener('click', (e) => {
        const prefBtn = e.target.closest('[data-pref-val]');
        if (prefBtn) {
            const group = prefBtn.closest('[data-pref-group]');
            if (!group) return;
            const key = group.getAttribute('data-pref-group');
            const val = prefBtn.getAttribute('data-pref-val');
            if (key === 'lang' && window.I18N) {
                window.I18N.setLang(val);
            }
            const next = { ...getPrefs(), [key]: val };
            localStorage.setItem(PREF_KEY, JSON.stringify(next));
            applyPrefs(next);
            return;
        }

        // Popover toggle
        const toggleBtn = e.target.closest('[data-popover-target]');
        if (toggleBtn) {
            const targetId = toggleBtn.getAttribute('data-popover-target');
            const panel = document.getElementById(targetId);
            if (panel) {
                const isOpen = panel.classList.toggle('open');
                toggleBtn.setAttribute('aria-expanded', String(isOpen));
            }
            return;
        }

        // Close popovers when clicking outside
        document.querySelectorAll('.popover-panel.open').forEach((panel) => {
            if (!panel.contains(e.target)) {
                panel.classList.remove('open');
            }
        });

        // Modal triggers
        const modalOpenBtn = e.target.closest('[data-open-modal]');
        if (modalOpenBtn) {
            const id = modalOpenBtn.getAttribute('data-open-modal');
            document.querySelectorAll('.modal-overlay.open').forEach((m) => {
                if (m.id !== id) window.ECModal.close(m.id);
            });
            window.ECModal.open(id);
            document.querySelectorAll('.popover-panel.open').forEach((p) => p.classList.remove('open'));
            return;
        }

        if (e.target.classList && e.target.classList.contains('modal-overlay') && e.target.classList.contains('open')) {
            window.ECModal.close(e.target.id);
            return;
        }

        const modalCloseBtn = e.target.closest('[data-close-modal]');
        if (modalCloseBtn) {
            const overlay = modalCloseBtn.closest('.modal-overlay');
            if (overlay) window.ECModal.close(overlay.id);
            return;
        }

        const pwToggleBtn = e.target.closest('[data-toggle-password]');
        if (pwToggleBtn) {
            const wrapper = pwToggleBtn.closest('.password-field');
            const input = wrapper ? wrapper.querySelector('input') : null;
            if (!input) return;
            const willShow = input.type === 'password';
            input.type = willShow ? 'text' : 'password';
            pwToggleBtn.setAttribute('data-visible', String(willShow));
            pwToggleBtn.setAttribute('aria-pressed', String(willShow));
            pwToggleBtn.setAttribute('aria-label', willShow ? 'Ẩn mật khẩu' : 'Hiện mật khẩu');
        }
    });

    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            document.querySelectorAll('.popover-panel.open').forEach((p) => p.classList.remove('open'));
            document.querySelectorAll('.modal-overlay.open').forEach((m) => window.ECModal.close(m.id));
        }
    });

    window.ECModal = {
        open(id) {
            const el = document.getElementById(id);
            if (!el) return;
            el.classList.add('open');
            el.setAttribute('aria-hidden', 'false');
        },
        close(id) {
            const el = document.getElementById(id);
            if (!el) return;
            el.classList.remove('open');
            el.setAttribute('aria-hidden', 'true');
            el.querySelectorAll('.password-field').forEach((wrapper) => {
                const input = wrapper.querySelector('input');
                const btn = wrapper.querySelector('[data-toggle-password]');
                if (input) input.type = 'password';
                if (btn) {
                    btn.setAttribute('data-visible', 'false');
                    btn.setAttribute('aria-pressed', 'false');
                    btn.setAttribute('aria-label', 'Hiện mật khẩu');
                }
            });
        }
    };

    document.querySelectorAll('.modal-overlay[data-auto-open="true"]').forEach((el) => {
        window.ECModal.open(el.id);
    });

    // Guest trial XP persistence
    window.ECGuestTrial = {
        getXP() {
            return parseInt(localStorage.getItem(XP_KEY) || '0', 10) || 0;
        },
        addXP(amount) {
            const next = this.getXP() + amount;
            localStorage.setItem(XP_KEY, String(next));
            this.syncUI();
            return next;
        },
        syncUI() {
            const xp = this.getXP();
            document.querySelectorAll('[data-guest-xp]').forEach((el) => {
                el.textContent = `${xp} XP`;
            });
            document.querySelectorAll('input[name="trial_xp"]').forEach((input) => {
                input.value = String(xp);
            });
            const targetXp = 1457;
            const pct = Math.min(100, Math.round((xp / targetXp) * 100));
            const remaining = Math.max(0, targetXp - xp);

            const bar = document.getElementById('seedProgressFill');
            if (bar) {
                bar.style.width = `${pct}%`;
            }
            const pctBadge = document.getElementById('seedPctBadge');
            if (pctBadge) {
                pctBadge.textContent = `${pct}%`;
            }
            const statusEl = document.getElementById('seedXpStatus');
            if (statusEl) {
                const isEn = window.I18N && window.I18N.getLang() === 'en';
                const remFmt = remaining.toLocaleString(isEn ? 'en-US' : 'vi-VN');
                statusEl.textContent = isEn
                    ? `${remFmt} XP left to reach Sprout`
                    : `Còn ${remFmt} XP để đạt Nảy mầm`;
            }
            const today = new Date().getDay();
            document.querySelectorAll('.seed-day-circle[data-day]').forEach((el) => {
                const isToday = Number(el.getAttribute('data-day')) === today;
                el.classList.toggle('is-today', isToday);
                if (xp > 0 && isToday) {
                    el.classList.add('is-done');
                }
            });
            const streakNum = document.getElementById('seedStreakNum');
            if (streakNum) {
                streakNum.textContent = xp > 0 ? '1' : '0';
            }
        }
    };

    window.ECGuestTrial.syncUI();

    // Full-screen Loading Overlay Lifecycle
    const loadingOverlay = document.getElementById('ecLoadingOverlay');
    let loadingSafetyTimer = null;

    function hideLoadingOverlay() {
        if (!loadingOverlay) return;
        loadingOverlay.classList.add('is-hidden');
        loadingOverlay.setAttribute('aria-hidden', 'true');
        if (loadingSafetyTimer) {
            clearTimeout(loadingSafetyTimer);
            loadingSafetyTimer = null;
        }
    }

    function showLoadingOverlay() {
        if (!loadingOverlay) return;
        loadingOverlay.classList.remove('is-hidden');
        loadingOverlay.setAttribute('aria-hidden', 'false');
        if (loadingSafetyTimer) clearTimeout(loadingSafetyTimer);
        loadingSafetyTimer = setTimeout(hideLoadingOverlay, 3500);
    }

    if (loadingOverlay) {
        loadingSafetyTimer = setTimeout(hideLoadingOverlay, 3500);
        if (document.readyState === 'complete') {
            hideLoadingOverlay();
        } else {
            window.addEventListener('load', hideLoadingOverlay, { once: true });
            document.addEventListener('DOMContentLoaded', () => {
                setTimeout(hideLoadingOverlay, 120);
            }, { once: true });
        }

        window.addEventListener('pageshow', (e) => {
            if (e.persisted) hideLoadingOverlay();
        });

        document.addEventListener('click', (e) => {
            if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
            const link = e.target.closest('a[href]');
            if (!link) return;
            if (link.hasAttribute('download')) return;
            const target = link.getAttribute('target');
            if (target && target !== '_self') return;
            const href = link.getAttribute('href') || '';
            if (!href || href.startsWith('#') || href.startsWith('javascript:') || href.startsWith('mailto:') || href.startsWith('tel:')) return;
            try {
                const url = new URL(link.href, window.location.origin);
                if (url.origin === window.location.origin && url.pathname !== window.location.pathname || url.search !== window.location.search) {
                    showLoadingOverlay();
                }
            } catch {
                // ignore invalid URLs
            }
        });

        document.addEventListener('submit', (e) => {
            if (e.target && e.target.id === 'supportChatForm') {
                e.preventDefault();
                const input = document.getElementById('supportChatInput');
                const box = document.getElementById('supportChatMessages');
                const msg = input ? input.value.trim() : '';
                if (!msg || !box) return;

                const userBubble = document.createElement('div');
                userBubble.style.cssText = 'align-self: flex-end; max-width: 85%; background: var(--forest); color: #FFFFFF; padding: 9px 12px; border-radius: 12px 12px 4px 12px;';
                userBubble.textContent = msg;
                box.appendChild(userBubble);
                input.value = '';
                box.scrollTop = box.scrollHeight;

                fetch('/api/support', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: msg })
                }).catch(() => {});

                setTimeout(() => {
                    const botBubble = document.createElement('div');
                    botBubble.style.cssText = 'align-self: flex-start; max-width: 85%; background: var(--pastel-light-soft); color: var(--text-main); padding: 9px 12px; border-radius: 12px 12px 12px 4px; border: 1px solid var(--border-color);';
                    botBubble.innerHTML = '<strong>EC Support:</strong> Cảm ơn bạn! Tin nhắn đã được chuyển tới Quản trị viên để hỗ trợ sớm nhất.';
                    box.appendChild(botBubble);
                    box.scrollTop = box.scrollHeight;
                }, 250);
                return;
            }
            if (e.defaultPrevented) return;
            const form = e.target;
            if (form && !form.hasAttribute('onsubmit')) {
                showLoadingOverlay();
            }
        });
    }
})();
