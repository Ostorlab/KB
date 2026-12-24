A lookup reads data from outside of the playbook: a file, a web page, a secret store or a DNS record. By default, Ansible marks this data as unsafe and never evaluates the templates that it contains.

The option `allow_unsafe_lookups` **removes this protection for all the lookups**. A text such as `{{ lookup('pipe', 'id') }}` in the data then becomes code, and Ansible runs it.

An attacker who can write in one of these sources, for example in a file of a managed server or in a shared configuration store, can run commands on the machine that starts the playbooks. This machine has the keys and the passwords of all the servers that it manages.

The following configuration allows it:

```ini
[defaults]
allow_unsafe_lookups = True
```
