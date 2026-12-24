A file is downloaded with an address that starts with `http://`. Plain HTTP gives **no proof of the origin of the file and no protection on the way**. Nothing else checks the content, because no checksum is given.

An attacker on the path between the machine and the server can answer in the place of the server. This can happen on a shared network, through a compromised DNS server or on a proxy. The attacker can then replace:

- A program or an archive, and run code on the machine, often as `root`.
- A package, with the same result.
- The key that verifies the packages of a repository. All the packages of the attacker are then accepted.

The following playbook downloads an archive without encryption:

=== "Ansible"

	```yaml
	- hosts: workers
	  tasks:
	    - ansible.builtin.get_url:
	        url: http://downloads.example.com/tool-1.4.2.tar.gz
	        dest: /tmp/tool.tar.gz
	```
