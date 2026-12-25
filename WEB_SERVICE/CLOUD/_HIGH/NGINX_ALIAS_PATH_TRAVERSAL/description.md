In nginx, `alias` replaces the address of a `location` with a directory. Here, the location has no slash at its end, and the directory has one. This small difference lets a client **leave the directory and read the files of its parent**.

nginx removes `/../` from an address before it looks for the location, but `/media../settings.py` has no such part, so it stays as it is. It starts with `/media`, so this location answers. nginx then puts the rest of the address, `../settings.py`, after the directory:

- `/media/photo.jpg` becomes `/srv/shop/media//photo.jpg`, which is in the directory.
- `/media../settings.py` becomes `/srv/shop/media/../settings.py`, which is `/srv/shop/settings.py`.

An attacker needs no account and no special tool. They can read each file of the parent directory and of all the directories below it that nginx itself can read. This is often the code of the application, with its passwords and its keys, the database file or the logs.

The following configuration gives the files of `/srv/shop/`:

=== "nginx"

	```nginx
	server {
	    listen 443 ssl;
	    server_name shop.example.com;

	    location /media {
	        alias /srv/shop/media/;
	    }
	}
	```
