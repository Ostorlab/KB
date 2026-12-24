The option `allow_unsafe_lookups` lets Ansible **execute the templates that it finds in the data of any lookup**. An attacker who can write in one of these sources can run commands on the control node, the machine that starts the playbooks. This machine has the keys and the passwords of all the servers that it manages.

A lookup reads data from outside of the playbook: a file, a web page, a secret store or a DNS record. By default, Ansible marks this data as unsafe and never evaluates the templates that it contains. With this option, a text such as `{{ lookup('pipe', 'id') }}` in the data becomes code, and the command `id` runs on the control node, not on the managed server.

The attacker can use any source that they can change, for example:

- A file of variables in a repository that several teams share.
- A secret or a parameter that another team owns.
- A web page or a DNS record that the playbook reads.

The following configuration in `ansible.cfg` allows it for every playbook that uses this file:

```ini
[defaults]
allow_unsafe_lookups = True
```
