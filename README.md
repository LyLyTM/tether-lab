# tether-lab

Kiểm toán số học chính xác (exact arithmetic, `Fraction`) các con số trong
abstract của TETHER — *Don't Summarize, Tether: Breaking Epistemic Decoupling
in Long-Horizon Search Agent* (Fengyuan Ran và cộng sự, arXiv:2612.44278,
nộp 28/12/2026). Chỉ đọc abstract chính thức trên arXiv; **không** tái lập
thí nghiệm gốc.

## Abstract nói gì

Search agent dài hạn tổng hợp bằng chứng trong cửa sổ ngữ cảnh hữu hạn; khi
bằng chứng bị đẩy ra (eviction), agent có thể trả lời đúng mà mất bằng chứng
hỗ trợ, hoặc truy xuất đúng tài liệu mà trả lời sai — tác giả gọi là
*epistemic decoupling*, với hai kiểu lỗi: *evidence evaporation* (tóm tắt
mất mát bỏ mất qualifier của nguồn) và *hypothesis contamination* (lịch sử
không giới hạn phạm vi mang phán đoán cũ qua lần đổi ứng viên). TETHER gồm
SAEV (Source-Anchored Evidence Views: tách bằng chứng đang dùng khỏi con
trỏ bền tới span đã kiểm chứng, khôi phục chính xác đoạn đã bị đẩy ra) và
CSSU (Candidate-Scoped State Updates: gắn trạng thái kiểm chứng vào ứng
viên đang xét, reset phán đoán/trích dẫn cũ khi đổi ứng viên). Trên 3
benchmark và 2 backbone, TETHER thắng 7 baseline ở cả accuracy lẫn evidence
grounding; trên DeepSeek-V4.1-Flash, hơn baseline mạnh nhất tương ứng
32,99 điểm phần trăm accuracy BrowseComp-Plus và 20,35 điểm support F1
MuSiQue-Ans; ablation xác nhận khôi phục sau eviction và **zero**
stale-pointer leakage.

Abstract **không** nêu: điểm tuyệt đối của TETHER/baseline, tên benchmark
thứ ba và backbone thứ hai, gain trên backbone thứ hai, cỡ mẫu, độ lớn
ablation từng thành phần, khoảng tin cậy, chi phí token của việc khôi phục.

## Phát hiện chính

- **Lưới thắng 84 ô, nhưng không độc lập.** 3 benchmark × 2 backbone × 7
  baseline × 2 metric = 84 so sánh thắng nếu câu "outperforms seven
  baselines in both..." đúng ở mọi setting. Sign-test đồ chơi cho p = 2⁻⁸⁴
  ≈ 5,17×10⁻²⁶ — nhưng các ô dùng chung câu hỏi/backbone nên con số này chỉ
  để đo thang, không phải ý nghĩa thống kê. Đọc gộp (thắng trung bình) yếu
  hơn nhiều so với đọc từng ô; abstract không phân biệt.
- **Biên độ gain chỉ in cho 1/3 lưới.** Gain có số chỉ ở 1 trong 2 backbone
  và 2 trong 3 benchmark: 2/6 setting. Backbone thứ hai và benchmark thứ ba
  chỉ biết "thắng", không biết thắng bao nhiêu — không loại trừ được gain
  gần 0 ở các ô còn lại.
- **+32,99 điểm hàm ý baseline ≤ 67,01%.** Gain tương đối tối thiểu
  3299/6701 ≈ 49,23%. Cắt lỗi phụ thuộc mạnh vào nền không nêu: baseline
  20% → cắt 41,24% lỗi; 40% → 54,98%; 60% → 82,47%; tại trần 67,01% → 100%.
  Cùng một "+32,99" có thể là cứu một baseline yếu hoặc gần như xóa sạch
  lỗi của baseline khá — abstract không phân biệt được.
- **+20,35 điểm F1 hàm ý baseline ≤ 79,65** (thang 0–100), gain tương đối
  tối thiểu 2035/7965 ≈ 25,55%. Tỉ lệ hai gain 3299/2035 ≈ 1,62 và hiệu
  12,64 điểm không so trực tiếp được: khác metric (accuracy vs support F1),
  khác benchmark, và "strongest respective baselines" có thể là hai baseline
  khác nhau.
- **Zero leakage không mẫu số thì không có cận.** 0 sự kiện trong n lần thử
  cho cận trên Clopper–Pearson 95% một phía: n=100 → 2,95%; n=500 → 0,60%;
  n=1.000 → 0,30%. Muốn cận dưới 1% cần n ≥ 299 lần thử sạch; dưới 0,1%
  cần n ≥ 2.995. Abstract không cho n nên "zero" chưa quy thành mức đảm bảo
  nào được.
- **Hai thành phần, một tổng.** SAEV và CSSU ánh xạ 1–1 với hai kiểu lỗi,
  nhưng ablation không có số: toàn bộ +32,99 có thể đến từ một thành phần
  và thành phần kia đóng góp ~0, vẫn khớp abstract. Đồ chơi chi phí token:
  span 500 token, con trỏ 10, tóm tắt 50 → tether rẻ hơn về token kỳ vọng
  khi xác suất đọc lại dưới 2/25 = 8%; span 2.000, tóm tắt 100 → hòa vốn ở
  4,5%. Chi phí khôi phục thật không nêu nên chưa cân được với gain.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 -m benchmarks.census
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Exact-arithmetic audit of the numbers in the TETHER abstract
(arXiv:2612.44278): 3 benchmarks × 2 backbones × 7 baselines × 2 metrics =
84 claimed winning comparisons (sign-test toy p = 2^-84, but cells are not
independent); gain magnitudes are printed for only 2 of 6 settings;
+32.99 pp implies a baseline at most 67.01% (relative gain at least
49.23%, error cut anywhere from 41% to 100% depending on the unstated
baseline); +20.35 F1 points implies a baseline at most 79.65; "zero
stale-pointer leakage" without a denominator gives no bound (n ≥ 299 clean
trials are needed for a 1% upper bound). Abstract-only; the original
experiments are not reproduced.
