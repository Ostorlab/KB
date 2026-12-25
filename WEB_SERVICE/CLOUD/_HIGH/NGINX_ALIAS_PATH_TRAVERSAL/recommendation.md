**End the location with a slash too:**

=== "nginx"

	```nginx
	server {
	    listen 443 ssl;
	    server_name shop.example.com;

	    location /media/ {
	        alias /srv/shop/media/;
	    }
	}
	```

- When the last part of the directory has the name of the location, use `root` instead, which has no such problem: `location /media/` with `root /srv/shop;`.
- Search all the files of nginx for `alias`, also the ones of the templates and of the included files, and compare the end of the two lines.
- Give nginx only the directories that it must publish. In a container, mount the public files alone, without the code of the application.
- If the server was on the internet, look in its access log for addresses with `../`. When there are some, replace every password and key that is in the parent directory.
