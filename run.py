docker run -d -p 3000:3000 --privileged --shm-size="2gb" -v $(pwd)/browser_data:/config linuxserver/webtop:ubuntu-xfce

while true; do echo "Staying alive..."; sleep 60; done
