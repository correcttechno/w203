source yolov8-env/bin/activate


apt update && apt upgrade -y
apt install build-essential libpcre3 libpcre3-dev libssl-dev zlib1g-dev git -y
cd /usr/local/src

wget http://nginx.org/download/nginx-1.25.3.tar.gz
tar -zxvf nginx-1.25.3.tar.gz

git clone https://github.com/arut/nginx-rtmp-module.git

cd nginx-1.25.3
./configure --with-http_ssl_module --add-module=../nginx-rtmp-module
make
make install

/usr/local/nginx

nano /usr/local/nginx/conf/nginx.conf

rtmp {
    server {
        listen 1935;   # RTMP port
        chunk_size 4096;

        application live {
            live on;
            record off;
        }
    }
}

/usr/local/nginx/sbin/nginx


ps aux | grep nginx
