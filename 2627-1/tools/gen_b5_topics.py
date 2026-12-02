"""Sinh tools/slides/bai-05/90-thao-luan.html (Phần 3: chủ đề thảo luận) từ danh sách chủ đề."""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "slides" / "bai-05" / "90-thao-luan.html"
IMG = "img/bai05/topics"


def p(label, text, cls=""):
    return ("p", label, cls, text)


def ul(label, items, cls="", cols=False):
    return ("ul", label, cls, items, cols)


def formula(tex):
    return ("formula", tex)


def A(*items):  # nhóm khối
    return list(items)


G1, G2, G3, G4 = ("Xác suất và mô phỏng", "Đại số tuyến tính và đồ thị", "Vectơ, xác suất và xếp hạng",
                  "Phân cụm và độ tương đồng")

TOPICS = [
    dict(img="traffic", group=G1, title="Mô phỏng giao thông bằng xác suất",
         caption="Mô hình Nagel–Schreckenberg do mã Python của chúng tôi chạy: các vệt đỏ là sóng ùn tắc lan ngược chiều xe chạy.",
         blocks=[p("Bài toán", "Tại sao một con đường có thể tắc nghẽn dù không xảy ra tai nạn?"),
                 ul("Sinh viên xây dựng", ["Mỗi xe có vận tốc và khoảng cách an toàn", "Xác suất giảm tốc", "Xác suất tăng tốc",
                                           "Quy tắc chuyển làn", "Mật độ phương tiện ảnh hưởng đến lưu lượng"], "r", True),
                 p("Toán học", "Probability Distribution, Markov Chain, Cellular Automata, Monte Carlo Simulation.", "m"),
                 p("Ứng dụng", "Tối ưu đèn giao thông, dự báo ùn tắc, mô phỏng giao thông đô thị.", "i")]),
    dict(img="cascade", group=G1, title="Lan truyền thông tin trên mạng xã hội",
         caption="Mô hình Independent Cascade trên đồ thị ngẫu nhiên; node càng lớn càng có nhiều quan hệ.",
         blocks=[p("Bài toán", "Một bài viết có thể lan truyền đến hàng triệu người như thế nào?"),
                 ul("Mô hình hóa", ["Mỗi người là một node", "Mỗi quan hệ là một edge", "Mỗi người có xác suất chia sẻ bài viết",
                                    "Người đã xem có xác suất tiếp tục chia sẻ", "Một số người có mức độ ảnh hưởng cao hơn"], "r", True),
                 p("Thuật toán", "Independent Cascade Model, Linear Threshold Model, Monte Carlo Simulation, Epidemic Models (SIR).", "m"),
                 p("Ứng dụng", "Viral Marketing, quảng cáo, phát hiện tin giả, phân tích hành vi người dùng.", "i")]),
    dict(img="fraud", group=G1, title="Phát hiện gian lận bằng Anomaly Detection",
         caption="Dữ liệu giao dịch giả lập; đường nét đứt là ranh giới Mahalanobis, các dấu × đỏ là giao dịch bất thường.",
         blocks=[p("Bài toán", "Một giao dịch có bình thường hay không?"),
                 p("Dữ liệu giả lập", "Số tiền, thời gian, địa điểm, tần suất giao dịch, khoảng cách giữa các giao dịch.", "r"),
                 p("Sinh viên khám phá", "Gaussian Distribution, Z-score, Bayesian Probability, Multivariate Gaussian, Isolation Forest.", "m"),
                 p("Ứng dụng", "Phát hiện gian lận ngân hàng, giao dịch bất thường, xâm nhập hệ thống.", "i")]),
    dict(img="maze", group=G1, title="Mê cung ngẫu nhiên và tìm đường",
         caption="Mê cung do Randomized DFS sinh ra; đường đỏ là lối đi ngắn nhất tìm bằng BFS.",
         blocks=[p("Bài toán", "Làm thế nào tạo ra vô số mê cung khác nhau và tìm đường đi ngắn nhất?"),
                 ul("Hai phần", ["Sinh mê cung ngẫu nhiên bằng Randomized DFS hoặc Randomized Prim", "Tìm đường bằng BFS, Dijkstra, A*"], "r"),
                 p("Có thể bổ sung", "Monte Carlo Tree Search, Randomized Backtracking.", "m"),
                 p("Ứng dụng", "Game AI, robot navigation, lập kế hoạch đường đi.", "i")]),
    dict(img="bandit", group=G1, title="Hệ thống đề xuất bằng Multi-Armed Bandit",
         caption="Mô phỏng 5 quảng cáo có tỉ lệ click khác nhau; đường càng thấp càng ít \"tiếc nuối\".",
         blocks=[p("Bài toán", "Một website có 5 quảng cáo, làm sao biết quảng cáo nào hiệu quả nhất mà không cần thử toàn bộ?"),
                 ul("Mỗi quảng cáo là một máy đánh bạc", ["Mỗi lần hiển thị có xác suất người dùng click", "Thuật toán quan sát kết quả",
                                                          "Tự điều chỉnh lựa chọn quảng cáo"], "r"),
                 p("Sinh viên so sánh", "Epsilon-Greedy, UCB, Thompson Sampling.", "m"),
                 p("Ứng dụng", "A/B Testing, quảng cáo trực tuyến, recommendation system, tối ưu trải nghiệm người dùng.", "i")]),
    dict(img="pi", group=G1, title="Ước lượng số Pi bằng Monte Carlo",
         caption="3000 điểm ngẫu nhiên trong hình vuông đơn vị; điểm xanh nằm trong đường tròn.",
         blocks=[p("Bài toán", "Bài dễ triển khai nhưng rất tốt để mở đầu: phát sinh hàng triệu điểm ngẫu nhiên trong hình vuông chứa đường tròn đơn vị."),
                 formula(r"\(\pi\approx 4\,\dfrac{N_{\text{inside}}}{N_{\text{total}}}\)"),
                 p("Sinh viên nghiên cứu", "Luật số lớn, hội tụ xác suất, sai số ước lượng, Confidence Interval, Importance Sampling.", "m"),
                 p("Ứng dụng", "Mô phỏng tài chính, vật lý, rendering, tích phân số.", "i")]),
    dict(img="queue", group=G1, title="Mô phỏng hàng đợi và tối ưu quầy phục vụ",
         caption="So sánh lý thuyết: 3 hàng riêng (3 × M/M/1) với 1 hàng chung (M/M/3) khi quầy ngày càng bận.",
         blocks=[p("Bài toán", "Một siêu thị có 3 quầy thanh toán. Nên phân khách vào từng quầy hay dùng một hàng đợi chung?"),
                 ul("Sinh viên tự mô phỏng", ["Khách đến theo phân phối Poisson", "Thời gian phục vụ theo phân phối Exponential",
                                              "Số quầy phục vụ thay đổi", "Khách có thể bỏ hàng nếu chờ quá lâu"], "r"),
                 p("Toán học", "Poisson Process, Exponential Distribution, Markov Chain, Queueing Theory (M/M/1, M/M/c).", "m"),
                 p("Ứng dụng", "Bệnh viện, ngân hàng, tổng đài, máy chủ web, hệ thống xử lý request.", "i")]),
    dict(img="password", group=G1, title="Tạo mật khẩu và kiểm tra độ an toàn",
         caption="Entropy lý thuyết của mật khẩu chọn ngẫu nhiên đều; mật khẩu do người đặt thường thấp hơn nhiều.",
         blocks=[p("Bài toán", "Hai mật khẩu có cùng độ dài nhưng tại sao độ an toàn khác nhau?"),
                 ul("Sinh viên tìm hiểu", ["Xác suất đoán trúng mật khẩu", "Entropy của Shannon", "Phân phối xác suất của ký tự",
                                           "Brute-force search", "Birthday Paradox"], "r", True),
                 p("Có thể làm", "Công cụ tính entropy và mô phỏng thời gian dò mật khẩu.", "m"),
                 p("Ứng dụng", "Cybersecurity, xác thực, bảo mật dữ liệu.", "i")]),
    dict(img="heatmap", group=G1, title="Bản đồ nhiệt và vị trí người dùng",
         caption="Từ các điểm check-in rời rạc (trái) đến bản đồ mật độ liên tục bằng KDE (phải).",
         blocks=[p("Bài toán", "Từ vài nghìn vị trí check-in, làm sao biết khu vực nào đông người nhất?"),
                 ul("Sinh viên", ["Sinh dữ liệu vị trí", "Tạo histogram 2D", "Dùng Kernel Density Estimation", "Thử Gaussian Kernel",
                                  "So sánh bandwidth", "Phát hiện các vùng tập trung"], "r", True),
                 p("Ứng dụng", "Phân tích vị trí khách hàng, quy hoạch đô thị, tối ưu vị trí cửa hàng, phân tích mật độ dân cư.", "i")]),
    dict(img="pagerank", group=G2, title="Xây dựng Google PageRank từ đầu",
         caption="Đồ thị 10 trang; kích thước và màu node tỉ lệ với PageRank tính bằng Power Iteration (d = 0,85).",
         blocks=[p("Bài toán", "Có 1.000 trang web, làm thế nào xác định trang nào quan trọng nhất?"),
                 p("Cần khám phá", "Directed Graph, Transition Probability Matrix, Markov Chain, Eigenvector, Power Iteration, Damping Factor.", "m"),
                 formula(r"\(\mathbf{r}=dP^{T}\mathbf{r}+\dfrac{1-d}{N}\mathbf{1}\)"),
                 p("Thử nghiệm", "Thay đổi cấu trúc mạng và damping factor, thêm các trang có nhiều liên kết, quan sát thứ hạng thay đổi.", "r"),
                 p("Ứng dụng", "Search Engine, xếp hạng tài liệu, đánh giá độ quan trọng của node trong mạng.", "i")]),
    dict(img="imgsim", group=G2, title="Tìm ảnh tương tự bằng Vector Space",
         caption="Mỗi ảnh là một điểm trong không gian đặc trưng; các ảnh gần ảnh truy vấn nhất được chọn ra.",
         blocks=[p("Bài toán", "Người dùng tải ảnh chiếc giày lên, hệ thống tìm những chiếc giày tương tự trong kho sản phẩm (không cần Deep Learning)."),
                 ul("Các bước", ["Biểu diễn mỗi ảnh bằng vectơ đặc trưng màu sắc", "Chuẩn hóa vectơ", "Tính khoảng cách giữa các vectơ",
                                 "Tìm Top-K ảnh gần nhất"], "r", True),
                 p("Khái niệm", "Vector Representation, Euclidean Distance, Cosine Similarity, Dot Product, Nearest Neighbor, Matrix Operations.", "m"),
                 p("Nâng cấp", "Dùng PCA hoặc embedding từ một mô hình pretrained.", "t"),
                 p("Ứng dụng", "E-commerce, tìm kiếm hình ảnh, recommendation, tìm kiếm tài liệu.", "i")]),
    dict(img="matfac", group=G2, title="Hệ gợi ý bằng Matrix Factorization",
         caption="Giấu 60% đánh giá, phân rã hạng 2 bằng Gradient Descent rồi dự đoán các ô còn trống.",
         blocks=[p("Bài toán", "Netflix làm thế nào đề xuất phim khi chưa biết người dùng thích phim nào?"),
                 formula(r"\(R\in\mathbb{R}^{m\times n},\qquad R\approx UV^{T}\)"),
                 p("Ký hiệu", r"\(m\) là số người dùng, \(n\) là số sản phẩm, \(R_{ij}\) là đánh giá của người dùng \(i\) cho sản phẩm \(j\)."),
                 p("Sinh viên tìm hiểu", "Matrix Factorization, Low-rank Approximation, Gradient Descent, Mean Squared Error, Regularization; sau đó dự đoán các ô còn trống và đề xuất sản phẩm.", "m"),
                 p("Ứng dụng", "Netflix, Spotify, Shopee, TikTok, thương mại điện tử.", "i")]),
    dict(img="spectral", group=G2, title="Phát hiện cộng đồng bằng Eigenvectors",
         caption="Ba nhóm sinh ngẫu nhiên; vectơ riêng của Laplacian tách các node thành ba cụm rõ rệt.",
         blocks=[p("Bài toán", "Một mạng xã hội có hàng nghìn người, làm sao tìm ra những nhóm người thường xuyên tương tác với nhau?"),
                 p("Sinh viên nghiên cứu", "Adjacency Matrix, Degree Matrix, Graph Laplacian, Eigenvalues, Eigenvectors, Spectral Clustering.", "m"),
                 formula(r"\(L=D-A\)"),
                 p("Cách làm", "Dùng các eigenvectors ứng với những eigenvalues nhỏ nhất để biểu diễn các node, rồi thực hiện clustering.", "r"),
                 p("Ứng dụng", "Social Network Analysis, phát hiện nhóm khách hàng, phát hiện cộng đồng, phân tích mạng lưới tội phạm.", "i")]),
    dict(img="boids", group=G3, title="Đàn chim: chuyển động tự nhiên",
         caption="Mô phỏng 140 đối tượng theo ba quy tắc Separation, Alignment, Cohesion cộng nhiễu ngẫu nhiên.",
         blocks=[p("Bài toán", "Làm thế nào mô phỏng hàng nghìn con chim bay thành đàn mà không cần điều khiển từng con?"),
                 ul("Mỗi đối tượng có vectơ vị trí và vận tốc; ba quy tắc", ["Separation: tránh va chạm", "Alignment: điều chỉnh hướng theo hàng xóm",
                                                                              "Cohesion: di chuyển về trung tâm nhóm"], "r"),
                 p("Toán học", "Vector Algebra, Probability, Random Walk, Spatial Neighborhood, Vector Normalization; thêm nhiễu ngẫu nhiên để chuyển động tự nhiên hơn.", "m"),
                 p("Ứng dụng", "Game, phim hoạt hình, mô phỏng đám đông, robotics.", "i")]),
    dict(img="ranking", group=G3, title="Tìm kiếm và xếp hạng sản phẩm",
         caption="Điểm xếp hạng là tổ hợp có trọng số của độ tương đồng, độ phổ biến và xác suất click (số liệu minh họa).",
         blocks=[p("Bài toán", "Khi tìm kiếm từ khóa \"giày thể thao\", làm sao xếp hạng 100.000 sản phẩm?"),
                 ul("Sinh viên tự xây dựng", ["Biểu diễn sản phẩm và truy vấn bằng vectơ", "Tính Cosine Similarity",
                                              "Kết hợp độ tương đồng, độ phổ biến và xác suất click", "Xếp hạng Top-K"], "r"),
                 p("Mở rộng", "TF-IDF, BM25, Vector Search, Learning to Rank, Bayesian Ranking.", "m"),
                 p("Ứng dụng", "Shopee, Amazon, Google Search, hệ thống tìm kiếm nội bộ.", "i")]),
    dict(img="bayes", group=G3, title="Phát hiện tin giả bằng Bayesian Network",
         caption="Sơ đồ minh họa: bốn yếu tố quan sát được cùng tác động lên xác suất một tin là giả.",
         blocks=[p("Bài toán", "Một tin tức có khả năng là giả hay thật dựa trên nguồn tin, nội dung, số lượng người chia sẻ và lịch sử của tác giả?"),
                 ul("Mô hình xác suất", ["Nguồn tin đáng tin cậy hay không", "Tác giả có lịch sử đăng tin sai hay không",
                                         "Có bao nhiêu người chia sẻ", "Nội dung có chứa các dấu hiệu đáng ngờ"], "r"),
                 p("Sinh viên tìm hiểu", "Conditional Probability, Bayes' Theorem, Bayesian Network, Naive Bayes, Probabilistic Graphical Models.", "m"),
                 p("Ứng dụng", "Kiểm duyệt nội dung, phát hiện spam, phân tích rủi ro.", "i")]),
    dict(img="warehouse", group=G4, title="Tối ưu vị trí đặt kho hàng",
         caption="K-means đặt 3 kho (ngôi sao đỏ) sao cho khoảng cách từ khách hàng đến kho gần nhất nhỏ.",
         blocks=[p("Bài toán", "Có vài trăm khách hàng rải trên bản đồ, nên đặt 3 kho ở đâu để tổng quãng đường giao hàng nhỏ nhất?"),
                 p("Toán học", "K-means, Geometry, Optimization.", "m"),
                 p("Cách làm", "Sinh vị trí khách hàng giả lập, chạy K-means, rồi so sánh với các vị trí kho chọn bằng tay.", "r")]),
    dict(img="customers", group=G4, title="Phân cụm khách hàng",
         caption="K-means chia khách hàng theo tần suất mua và mức chi tiêu; dấu X đỏ là tâm cụm.",
         blocks=[p("Bài toán", "Từ lịch sử mua hàng, làm sao chia khách hàng thành vài nhóm có hành vi giống nhau?"),
                 p("Toán học", "K-means, Euclidean Distance.", "m"),
                 p("Cách làm", "Chuẩn hóa các đặc trưng (tần suất mua, chi tiêu), chạy K-means rồi đặt tên và mô tả từng nhóm.", "r")]),
    dict(img="plagiarism", group=G4, title="Phát hiện đạo văn",
         caption="Độ tương đồng Jaccard giữa các cụm 3 từ: văn bản A và B gần như trùng, E chép một phần của A.",
         blocks=[p("Bài toán", "Làm sao tìm hai văn bản giống nhau trong hàng triệu văn bản mà không phải so sánh từng cặp?"),
                 p("Toán học", "TF-IDF, Cosine Similarity, MinHash.", "m"),
                 p("Cách làm", "Cắt văn bản thành các cụm từ (shingle), tính độ tương đồng Jaccard, rồi dùng MinHash để rút gọn.", "r")]),
]


def render_block(b):
    if b[0] == "formula":
        return f'              <div class="formula">{b[1]}</div>'
    if b[0] == "p":
        _, label, cls, text = b
        return f'              <p><span class="lab {cls}">{escape(label, quote=False)}</span>{escape(text, quote=False)}</p>'
    _, label, cls, items, cols = b
    lis = "".join(f"<li>{escape(i, quote=False)}</li>" for i in items)
    return (f'              <p><span class="lab {cls}">{escape(label, quote=False)}</span></p>\n'
            f'              <ul class="{"cols2" if cols else ""}">{lis}</ul>')


def render(i, t):
    body = "\n".join(render_block(b) for b in t["blocks"])
    return f'''        <section class="fact topic">
          <span class="fact-no">Chủ đề {i} · {t["group"]}</span>
          <h2>{escape(t["title"], quote=False)}</h2>
          <div class="fact-body" style="grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)">
            <div class="fact-text">
{body}
            </div>
            <figure class="fact-fig">
              <img src="{IMG}/{t["img"]}.png" alt="{escape(t["title"])}" style="max-height:380px">
              <figcaption>{escape(t["caption"], quote=False)}</figcaption>
            </figure>
          </div>
        </section>
'''


html = f'''
      <section>
        <section>
          <h1><span class="text-light">Phần 3</span><br>Thảo luận</h1>
          <p class="text-light">{len(TOPICS)} chủ đề để sinh viên tự xây dựng mô phỏng, thử nghiệm và thảo luận<br>toán học đứng sau mỗi bài toán.</p>
        </section>

''' + "\n".join(render(i + 1, t) for i, t in enumerate(TOPICS)) + "      </section>\n"
OUT.write_text(html, encoding="utf-8")
print(len(TOPICS), "chủ đề ->", OUT)
