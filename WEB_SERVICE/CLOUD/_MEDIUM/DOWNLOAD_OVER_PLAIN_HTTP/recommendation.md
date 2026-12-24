Use an address that starts with `https://`, and **give the checksum of the file**. The checksum also protects against a change on the server itself:

=== "Ansible"

	```yaml
	- hosts: workers
	  tasks:
	    - ansible.builtin.get_url:
	        url: https://downloads.example.com/tool-1.4.2.tar.gz
	        dest: /tmp/tool.tar.gz
	        checksum: sha256:<SHA256_OF_THE_REVIEWED_FILE>
	```

- When the server has no HTTPS, copy the file to a server of your own that has it, and check its content once before you publish it there.
- For a package, prefer a repository with signed packages, and get the key of the repository over HTTPS.
- `ansible.builtin.unarchive` cannot check a checksum. Download the archive with `ansible.builtin.get_url` first, then extract the local file.
