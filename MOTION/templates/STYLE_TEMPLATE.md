# Mẫu thêm phong cách
Tạo thư mục styles/<style-id>/ với PROFILE.md (mục tiêu, visual, motion, camera, audio, script, output, user preferences và phạm vi), REGRESSIONS.md (ID, ngày, nguồn, lỗi, nguyên nhân, phòng ngừa, test, severity, trạng thái, evidence), QA.md (gates và regression mapping), SOURCES.md (provenance, license, uncertainty). Cập nhật INDEX và CHANGELOG. Ghi draft cho đề xuất, không điền giả dữ liệu. Không lấy mặc định style khác làm yêu cầu đã duyệt.

Mỗi hồ sơ khai báo style ID ổn định, tên/alias, phạm vi sử dụng, đặc trưng nhận diện, pipeline, giới hạn, chi phí/phụ thuộc (nếu có), trạng thái draft/đã thử nghiệm/đã duyệt với bằng chứng; nêu rõ quy tắc không được kế thừa từ style khác. INDEX phải liên kết PROFILE, REGRESSIONS, QA, SOURCES; không gán style mới thành mặc định. Khi nghiên cứu style mới, không coi việc nhập skill là sự lựa chọn sản xuất hay sự phê duyệt thẩm mỹ.

Voice: kế thừa MOTION/VOICE_POLICY.md (Vibi-first) cho mọi style có lời; chỉ định delivery phù hợp style, không tự đổi provider.

## Ranh giới tri thức
Chỉ ghi quy tắc có thể áp dụng lại, điều kiện và test. Không ghi chi tiết lỗi hoặc trạng thái sửa của từng video; lưu riêng trong workspace. Xem [LEARNING_PROTOCOL.md](../LEARNING_PROTOCOL.md).
