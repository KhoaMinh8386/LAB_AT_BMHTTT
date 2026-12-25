# Thang Đo Đánh Giá Độ Khả Dụng Hệ Thống (System Usability Scale - SUS)

Tài liệu này chuẩn hóa thang đo SUS 10 câu hỏi phục vụ đánh giá mức độ khả dụng của các cẩm nang an ninh mạng (Baseline Guide vs. Role-aware Guide), áp dụng trong cả mô hình mô phỏng thuật toán và thử nghiệm người thật.

---

## 1. Nguồn Gốc và Tiêu Chuẩn Học Thuật
- **Tác giả gốc:** Brooke, J. (1996). *SUS: A 'quick and dirty' usability scale.* Usability evaluation in industry, 189(194), 4–7.
- **Thang đo:** Thang đo Likert 5 mức độ từ 1 (Hoàn toàn không đồng ý / Strongly Disagree) đến 5 (Hoàn toàn đồng ý / Strongly Agree).

---

## 2. 10 Câu Hỏi Chuẩn (Song Ngữ Anh – Việt)

| # | Câu hỏi gốc tiếng Anh (Brooke, 1996) | Bản dịch tiếng Việt chuẩn hóa | Tính chất câu hỏi |
|---|---|---|---|
| **Q1** | I think that I would like to use this guide frequently. | Tôi nghĩ rằng tôi sẽ muốn sử dụng cẩm nang hướng dẫn này thường xuyên khi gặp vấn đề an ninh mạng. | Tích cực (Câu lẻ) |
| **Q2** | I found the guide unnecessarily complex. | Tôi thấy cẩm nang hướng dẫn này phức tạp một cách không cần thiết. | Tiêu cực (Câu chẵn) |
| **Q3** | I thought the guide was easy to use. | Tôi thấy cẩm nang hướng dẫn này rất dễ sử dụng. | Tích cực (Câu lẻ) |
| **Q4** | I think that I would need the support of a technical person to be able to use this guide. | Tôi nghĩ rằng tôi sẽ cần sự hỗ trợ của một chuyên gia kỹ thuật để có thể làm theo cẩm nang này. | Tiêu cực (Câu chẵn) |
| **Q5** | I found the various functions/steps in this guide were well integrated. | Tôi thấy các bước và hướng dẫn trong cẩm nang này được liên kết rất mạch lạc, chặt chẽ. | Tích cực (Câu lẻ) |
| **Q6** | I thought there was too much inconsistency in this guide. | Tôi nghĩ rằng có quá nhiều điểm mâu thuẫn, không nhất quán trong cẩm nang này. | Tiêu cực (Câu chẵn) |
| **Q7** | I would imagine that most people would learn to use this guide very quickly. | Tôi nghĩ rằng hầu hết mọi người sẽ học được cách sử dụng cẩm nang này rất nhanh chóng. | Tích cực (Câu lẻ) |
| **Q8** | I found the guide very cumbersome/awkward to use. | Tôi thấy cẩm nang này rất cồng kềnh, bất tiện khi thao tác theo. | Tiêu cực (Câu chẵn) |
| **Q9** | I felt very confident using the guide. | Tôi cảm thấy rất tự tin và an tâm khi làm theo cẩm nang hướng dẫn này. | Tích cực (Câu lẻ) |
| **Q10** | I needed to learn a lot of things before I could get going with this guide. | Tôi cần phải học hỏi quá nhiều điều mới trước khi có thể bắt đầu làm theo cẩm nang này. | Tiêu cực (Câu chẵn) |

---

## 3. Quy Tắc Tính Điểm Chuẩn Xác (Strict Scoring Formula)
Cho $x_i \in [1, 5]$ là điểm trả lời của câu thứ $i$:
1. Đối với các câu lẻ ($i \in \{1, 3, 5, 7, 9\}$):
   $$\text{Score}_i = x_i - 1$$
2. Đối với các câu chẵn ($i \in \{2, 4, 6, 8, 10\}$):
   $$\text{Score}_i = 5 - x_i$$
3. Tổng điểm SUS quy đổi trên thang 100 điểm:
   $$\text{SUS Score} = 2.5 \times \sum_{i=1}^{10} \text{Score}_i$$

*Miền giá trị:* Điểm SUS nằm trong đoạn $[0, 100]$. Điểm 68 được coi là ngưỡng trung bình khả dụng chuẩn quốc tế (Bangor et al., 2008). Điểm $\ge 70$ đạt mức chấp nhận tốt (Good/Acceptable); điểm $\ge 85$ đạt mức xuất sắc (Excellent).
