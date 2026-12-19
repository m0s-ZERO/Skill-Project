# サーバーの起動設定
bind = "127.0.0.1:8000"

# Workerプロセス数
workers = 2

# Workerの処理方式
worker_class = "sync"

# ログレベル
loglevel = "info"

# アクセスログ
accesslog = "-"

# エラーログ
errorlog = "-"

# リクエスト処理のタイムアウト（秒）
timeout = 30

# Workerの再起動間隔
max_requests = 1000

# Worker再起動時のばらつき
max_requests_jitter = 50