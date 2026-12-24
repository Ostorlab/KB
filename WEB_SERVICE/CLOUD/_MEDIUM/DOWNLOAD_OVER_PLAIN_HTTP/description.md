A file is downloaded over plain HTTP and without a checksum, so **nothing proves that it is the right file**. An attacker on the path between the machine and the server can answer in its place and send another file. This is a machine-in-the-middle attack, and Ansible does not notice it.

The attacker can be on the same network, control its DNS server or its proxy, or control a mirror. They can then replace:

- The key that verifies the packages of a repository. The machine then accepts every package that the attacker signs, also after the playbook ends.
- A script or an archive. The next task runs it or extracts it, often as `root`.
- A package that is installed from its file. Its installation scripts run as `root`.

The following playbook downloads an archive without encryption:

=== "Ansible"

	```yaml
	- hosts: workers
	  tasks:
	    - ansible.builtin.get_url:
	        url: http://downloads.example.com/tool-1.4.2.tar.gz
	        dest: /tmp/tool.tar.gz
	```
