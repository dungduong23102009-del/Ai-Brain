# Acceptance gates
- Visual: đối chiếu screenshot desktop/mobile với reference đã duyệt; typography, spacing, asset consistency, không clipping.
- Motion: ghi screen recording slider, drag/swipe carousel, chuyển cảnh; không nhảy layout, không khóa scroll, không giật khi thao tác nhanh; keyboard và prefers-reduced-motion.
- Functional: tìm kiếm/lọc repo, liên kết thật, loading/error/empty state; không bịa dữ liệu.
- Performance: đo thực tế trên desktop/mobile, lazy load asset; ghi môi trường và chỉ số, chốt budget trước triển khai.
- Security: không client-side secrets, không đưa session Flow vào app, kiểm tra license asset.
- Regression log: chưa có lỗi đã xác minh cho dự án website.
