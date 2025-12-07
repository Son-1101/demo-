# gunicorn_config.py

# 1. Liên kết và Cổng (Socket Binding)
# Gunicorn sẽ lắng nghe trên cổng 8000 của giao diện loopback (chỉ nội bộ máy chủ mới truy cập được)
# Nginx sẽ proxy tới địa chỉ này.
bind = '127.0.0.1:8000' 

# 2. Số lượng Worker Processes
# Số worker thường được đặt là (2 * số lõi CPU) + 1. 
# Ví dụ: Máy chủ có 2 lõi CPU sẽ dùng 5 worker.
workers = 4 

# 3. Timeout (Thời gian chờ tối đa)
# Thời gian chờ (tính bằng giây) trước khi worker bị coi là bị treo và được khởi động lại.
# Điều này giúp chống lại các worker bị treo (hang) do I/O hoặc lỗi logic.
timeout = 30

# 4. Kiểu Worker (Worker Class)
# Sử dụng 'sync' (đồng bộ) là mặc định và phù hợp với hầu hết các ứng dụng Flask cơ bản.
#worker_class = 'sync' 

# 5. Log Levels (Mức độ ghi Log)
# Đặt log level thành 'info' để ghi lại các thông tin cơ bản về quá trình chạy.
loglevel = 'info'

# 6. Log Files (Định hướng đầu ra)
# Đặt log ra file hoặc dùng standard output/error (STDERR/STDOUT) để Systemd/Docker quản lý.
# accesslog = '/var/log/gunicorn/access.log'
# errorlog = '/var/log/gunicorn/error.log'

# 7. Tên Module và Đối tượng Flask
# Không cần thiết phải đặt ở đây nếu bạn chạy lệnh "gunicorn app:app" nhưng 
# tôi sẽ cung cấp cho tính đầy đủ của file cấu hình.
# module = 'app:app'