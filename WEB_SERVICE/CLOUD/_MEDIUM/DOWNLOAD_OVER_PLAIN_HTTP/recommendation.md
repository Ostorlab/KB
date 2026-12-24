Use an address that starts with `https://`, and **give the checksum of the file**. HTTPS proves which server answers. With the checksum, the task fails when the file is not the one that you reviewed, so it also protects against a change on the server itself:

=== "Ansible"

	```yaml
	- hosts: workers
	  tasks:
	    - ansible.builtin.get_url:
	        url: https://downloads.example.com/tool-1.4.2.tar.gz
	        dest: /tmp/tool.tar.gz
	        checksum: sha256:<SHA256_OF_THE_REVIEWED_FILE>
	```

- To get the checksum, download the file once, check it with the signature or the checksum that its author publishes, then run `sha256sum tool-1.4.2.tar.gz`.
- When the server has no HTTPS, copy the file that you checked to a server of your own that has it, and keep the checksum in the task.
- Do not turn off the check of the certificate with `validate_certs: false`. The attack is then possible again.
- For a package, prefer a repository with signed packages, and get its key over HTTPS: `gpgcheck: true` and a `gpgkey` that starts with `https://` in `ansible.builtin.yum_repository`, or `signed_by` in `ansible.builtin.deb822_repository`.

The module `ansible.builtin.unarchive` cannot check a checksum. Download the archive first, then extract the file that is on the machine:

=== "Ansible"

	```yaml
	- hosts: workers
	  tasks:
	    - ansible.builtin.get_url:
	        url: https://downloads.example.com/tool-1.4.2.tar.gz
	        dest: /tmp/tool.tar.gz
	        checksum: sha256:<SHA256_OF_THE_REVIEWED_FILE>
	    - ansible.builtin.unarchive:
	        src: /tmp/tool.tar.gz
	        dest: /opt/tool
	        remote_src: true
	```
