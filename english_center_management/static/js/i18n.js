/**
 * Centralized i18n Engine for EC English Center
 * - Exposes window.I18N = { getLang, setLang, apply, t, DICT }
 * - Persists language in localStorage under 'ec_lang' (and syncs 'ec_display_prefs_v1')
 * - Automatically translates newly added DOM nodes via MutationObserver
 */
(function () {
    const LANG_KEY = 'ec_lang';
    const PREF_KEY = 'ec_display_prefs_v1';

    window.EC_TERMS_CONFIG = {
        updatedDate: '09/12/2026',
        version: 'v1.0',
        email: '[...]',
        phone: '[...]',
        address: '[...]'
    };

    const DICT = {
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
            pw_hide: 'Ẩn mật khẩu',
            seed_heading: 'Hạt giống',
            seed_stage_01: 'Hạt giống',
            seed_stage_02: 'Nảy mầm',
            seed_stage_03: 'Phát triển thân',
            seed_stage_04: 'Phân cành',
            seed_stage_05: 'Ra lá',
            seed_stage_06: 'Kết trái',
            seed_streak_unit: 'ngày học liên tiếp',
            seed_streak_desc: 'Học một bài hoặc ôn thẻ để nhóm lửa. Ngày nào cũng học, chuỗi dài thêm một ngày.',
            floating_products: 'Sản phẩm',
            floating_support: 'Hỗ trợ',
            products_modal_title: 'Sản phẩm & Khóa học EC English Center',
            support_modal_title: 'Hỗ trợ nhanh EC English Center',
            seed_sunflower_caption: 'Hạt hướng dương — biểu tượng của sự bền bỉ và luôn hướng tới tương lai.',
            terms_link: 'Điều khoản sử dụng',
            terms_title: 'EC English Center — Điều khoản sử dụng',
            terms_s1_title: '1. Phạm vi áp dụng',
            terms_s1_body: 'Điều khoản này áp dụng khi bạn truy cập và sử dụng website EC English Center ở chế độ Khách (Guest) hoặc các tài khoản Học viên (Student), Giảng viên (Teacher) và Quản trị viên (Admin). Các chi tiết khóa học, lộ trình, lịch học và tính năng hiển thị trên web có thể được cập nhật theo từng giai đoạn vận hành của trung tâm.',
            terms_s2_title: '2. Học thử, tài khoản và phân quyền',
            terms_s2_li1: 'Khách: Có thể xem giới thiệu lộ trình, học thử bài mở đầu và gửi yêu cầu tư vấn/đăng ký theo hướng dẫn trên hệ thống.',
            terms_s2_li2: 'Tài khoản người dùng: Mỗi người sử dụng tài khoản thuộc quyền quản lý của mình và chịu trách nhiệm bảo mật thông tin đăng nhập. Người chưa đủ tuổi thành niên cần có sự đồng ý/hỗ trợ của phụ huynh hoặc người giám hộ khi đăng ký học.',
            terms_s2_li3: 'Quản lý & xử lý tài khoản: Admin có thể cấp tài khoản, duyệt xếp lớp, tạm khóa tài khoản hoặc chuyển trạng thái nghỉ học / xóa hồ sơ theo quy định và tình trạng dữ liệu học tập của người dùng. Tài khoản có hành vi phá hoại hệ thống, quấy rối, gửi nội dung vi phạm hoặc khai thác trái phép có thể bị hạn chế quyền truy cập.',
            terms_s3_title: '3. Học liệu, bài tập và tiến độ học tập',
            terms_s3_body: 'Toàn bộ bài học, câu hỏi luyện tập, tài liệu và cấu trúc lộ trình trên hệ thống thuộc quyền quản lý của EC English Center hoặc đơn vị cấp phép tương ứng. Bạn được sử dụng cho mục đích học tập và giảng dạy trong hệ thống; không sao chép, phát tán hoặc khai thác thương mại trái phép khi chưa được chấp thuận. Kết quả luyện tập, điểm đánh giá và tiến độ trên hệ thống nhằm hỗ trợ theo dõi học tập và trao đổi với giảng viên/trung tâm.',
            terms_s4_title: '4. Lịch học, thông báo và hỗ trợ',
            terms_s4_body: 'Lịch học, phòng/link học và thông báo lớp học được cập nhật trên hệ thống theo phân công của giảng viên và ban quản trị; khi có thay đổi đột xuất, hệ thống sẽ gửi thông báo tới các bên liên quan. Tin nhắn hoặc yêu cầu gửi qua kênh Hỗ trợ được chuyển đến bộ phận quản trị/hỗ trợ để tiếp nhận và phản hồi.',
            terms_s5_title: '5. Giới hạn trách nhiệm và dữ liệu cá nhân',
            terms_s5_body: 'EC English Center nỗ lực duy trì hệ thống ổn định, đồng bộ dữ liệu và chính xác, tuy nhiên không cam kết dịch vụ không bao giờ gián đoạn do bảo trì, lỗi mạng hoặc sự cố kỹ thuật ngoài tầm kiểm soát. Việc thu thập và xử lý dữ liệu cá nhân thực hiện theo Chính sách bảo vệ dữ liệu cá nhân của hệ thống.',
            terms_s6_title: '6. Liên hệ',
            terms_s6_prefix: 'Mọi thắc mắc, yêu cầu hỗ trợ hoặc đề nghị cập nhật/xóa tài khoản vui lòng liên hệ qua kênh Hỗ trợ trên website hoặc thông tin liên hệ chính thức của EC English Center',
            footer_eyebrow: 'EC ENGLISH CENTER · LEARNING PATHWAY',
            'footer.title': 'Vươn mình cùng hướng dương, vững vàng tiếng Anh mỗi chặng.',
            'footer.subtitle': 'Hệ thống học theo lộ trình thông minh IELTS & TOEIC.',
            'footer.btn_trial': 'Học thử ngay ▶',
            'footer.btn_register': 'Đăng ký lộ trình',
            'footer.terms': 'Điều khoản sử dụng',
            'footer.privacy': 'Chính sách bảo vệ dữ liệu cá nhân',
            'footer.copyright': '© 2026 EC English Center'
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
            pw_hide: 'Hide password',
            seed_heading: 'Seed',
            seed_stage_01: 'Seed',
            seed_stage_02: 'Sprout',
            seed_stage_03: 'Stem Growth',
            seed_stage_04: 'Branching',
            seed_stage_05: 'Leafing',
            seed_stage_06: 'Fruiting',
            seed_streak_unit: 'day streak',
            seed_streak_desc: 'Complete a lesson or review flashcards to light the flame. Study every day to grow your streak.',
            floating_products: 'Products',
            floating_support: 'Support',
            products_modal_title: 'EC English Center Products & Courses',
            support_modal_title: 'EC English Center Quick Support',
            seed_sunflower_caption: 'Sunflower seed — a symbol of resilience and always looking toward the future.',
            terms_link: 'Terms of Use',
            terms_title: 'EC English Center — Terms of Use',
            terms_s1_title: '1. Scope of Application',
            terms_s1_body: 'These terms apply when you access and use the EC English Center website in Guest mode or with Student, Teacher, and Admin accounts. Course details, learning roadmaps, schedules, and features displayed on the web may be updated across operational phases of the center.',
            terms_s2_title: '2. Free Trial, Accounts, and Permissions',
            terms_s2_li1: 'Guest: May preview the learning roadmap, try the opening lesson, and submit consultation/registration requests as guided on the platform.',
            terms_s2_li2: 'User Accounts: Each user operates their assigned account and is responsible for keeping login credentials secure. Minors require parental or guardian consent/assistance when registering.',
            terms_s2_li3: 'Account Management: Admins may issue accounts, approve class placements, temporarily suspend accounts, or mark students as dropped / delete records in accordance with center policies. Accounts engaging in abuse, harassment, or unauthorized exploitation may have access restricted.',
            terms_s3_title: '3. Materials, Assignments, and Learning Progress',
            terms_s3_body: 'All lessons, practice questions, materials, and roadmap structures on the platform are managed by EC English Center or respective licensors. You may use them for learning and teaching within the system; unauthorized copying, redistribution, or commercial exploitation is prohibited. Practice results, scores, and progress support learning tracking and communication with teachers/the center.',
            terms_s4_title: '4. Schedule, Notifications, and Support',
            terms_s4_body: 'Class schedules, rooms/links, and announcements are updated on the system by teachers and administrators; in case of sudden changes, notifications are sent to relevant parties. Messages submitted via the Support channel are forwarded to the administration/support team for review and response.',
            terms_s5_title: '5. Limitation of Liability and Personal Data',
            terms_s5_body: 'EC English Center strives to maintain a stable, synchronized, and accurate system, but cannot guarantee uninterrupted service due to maintenance, network issues, or technical events beyond our control. Personal data collection and processing follow the system Privacy Policy.',
            terms_s6_title: '6. Contact',
            terms_s6_prefix: 'For any questions, support requests, or account update/deletion inquiries, please reach out via the website Support channel or official EC English Center contact details',
            footer_eyebrow: 'EC ENGLISH CENTER · LEARNING PATHWAY',
            'footer.title': 'Grow like a sunflower, master English at every stage.',
            'footer.subtitle': 'Smart stage-based IELTS & TOEIC learning system.',
            'footer.btn_trial': 'Try now ▶',
            'footer.btn_register': 'Register pathway',
            'footer.terms': 'Terms of Use',
            'footer.privacy': 'Personal Data Protection Policy',
            'footer.copyright': '© 2026 EC English Center'
        }
    };

    function getLang() {
        try {
            const direct = localStorage.getItem(LANG_KEY);
            if (direct === 'en' || direct === 'vi') return direct;
            const prefs = JSON.parse(localStorage.getItem(PREF_KEY) || '{}');
            if (prefs.lang === 'en' || prefs.lang === 'vi') return prefs.lang;
        } catch {
            // ignore storage errors
        }
        return 'vi';
    }

    function t(key) {
        const lang = getLang();
        const dict = DICT[lang] || DICT.vi;
        return dict[key] !== undefined ? dict[key] : (DICT.vi[key] || key);
    }

    let isApplying = false;

    function apply(root) {
        if (isApplying) return;
        isApplying = true;
        try {
            const lang = getLang();
            const dict = DICT[lang] || DICT.vi;
            const scope = root && root.querySelectorAll ? root : document;

            window.EC_CURRENT_LANG = lang;
            document.documentElement.setAttribute('data-lang', lang);
            document.documentElement.lang = lang;

            scope.querySelectorAll('[data-i18n]').forEach((el) => {
                const key = el.getAttribute('data-i18n');
                if (dict[key] !== undefined && el.textContent !== dict[key]) {
                    el.textContent = dict[key];
                }
            });

            scope.querySelectorAll('[data-i18n-placeholder]').forEach((el) => {
                const key = el.getAttribute('data-i18n-placeholder');
                if (dict[key] !== undefined) {
                    el.setAttribute('placeholder', dict[key]);
                }
            });

            scope.querySelectorAll('[data-i18n-title]').forEach((el) => {
                const key = el.getAttribute('data-i18n-title');
                if (dict[key] !== undefined) {
                    el.setAttribute('title', dict[key]);
                }
            });

            scope.querySelectorAll('[data-i18n-aria]').forEach((el) => {
                const key = el.getAttribute('data-i18n-aria');
                if (dict[key] !== undefined) {
                    el.setAttribute('aria-label', dict[key]);
                }
            });

            scope.querySelectorAll('[data-i18n-en]').forEach((el) => {
                if (!el.dataset.i18nVi) {
                    el.dataset.i18nVi = el.textContent;
                }
                const nextText = lang === 'en' ? el.dataset.i18nEn : el.dataset.i18nVi;
                if (el.textContent !== nextText) {
                    el.textContent = nextText;
                }
            });

            document.querySelectorAll('[data-pref-group="lang"] [data-pref-val]').forEach((btn) => {
                btn.classList.toggle('active', btn.getAttribute('data-pref-val') === lang);
            });

            const cfg = window.EC_TERMS_CONFIG || {};
            scope.querySelectorAll('[data-terms-meta]').forEach((el) => {
                el.textContent = lang === 'en'
                    ? `Last updated: ${cfg.updatedDate || '09/12/2026'} · Web version: ${cfg.version || 'v1.0'}`
                    : `Cập nhật lần cuối: ${cfg.updatedDate || '09/12/2026'} · Phiên bản web: ${cfg.version || 'v1.0'}`;
            });
            scope.querySelectorAll('[data-terms-contact]').forEach((el) => {
                el.textContent = lang === 'en'
                    ? `(Email: ${cfg.email || '[...]'} · Phone: ${cfg.phone || '[...]'} · Address: ${cfg.address || '[...]'})`
                    : `(Email: ${cfg.email || '[...]'} · Điện thoại: ${cfg.phone || '[...]'} · Địa chỉ: ${cfg.address || '[...]'})`;
            });
        } finally {
            isApplying = false;
        }
    }

    function setLang(lang) {
        const normalized = lang === 'en' ? 'en' : 'vi';
        try {
            localStorage.setItem(LANG_KEY, normalized);
            const prefs = JSON.parse(localStorage.getItem(PREF_KEY) || '{}');
            prefs.lang = normalized;
            localStorage.setItem(PREF_KEY, JSON.stringify(prefs));
        } catch {
            // ignore storage errors
        }
        apply(document);
    }

    window.I18N = {
        DICT,
        getLang,
        setLang,
        apply,
        t
    };
    window.EC_TRANSLATIONS = DICT;
    window.applyLanguage = setLang;

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', () => apply(document));
    } else {
        apply(document);
    }

    // Auto-translate dynamically inserted DOM nodes
    const observer = new MutationObserver((mutations) => {
        if (isApplying) return;
        for (const m of mutations) {
            for (const node of m.addedNodes) {
                if (node.nodeType === 1) {
                    apply(node);
                }
            }
        }
    });

    if (document.body) {
        observer.observe(document.body, { childList: true, subtree: true });
    } else {
        document.addEventListener('DOMContentLoaded', () => {
            if (document.body) {
                observer.observe(document.body, { childList: true, subtree: true });
            }
        });
    }
})();
