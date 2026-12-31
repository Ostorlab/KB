The option `mode` of an Ansible task sets who can read, change and execute a file. **A mode without quotes and without a zero at its start, such as `mode: 755`, does not set the permissions that the playbook shows. Ansible receives a decimal number, and the file gets the mode `1363`. This file is world-writable: every user of the server can change it. An owner other than root cannot read it anymore.**

The digits of a mode are an octal number. In quotes, Ansible reads them in this way. Without quotes, the YAML parser decides. Ansible uses PyYAML, which follows YAML 1.1: a number with a zero at its start, such as `0755`, is octal, and a number such as `755` is decimal. So `mode: 755` gives Ansible the decimal number 755, which is `1363` in octal.

The last three digits are the permissions of the owner, of the group and of everyone else. The `1` in front of them is the sticky bit. It changes nothing on a file. `ls -l` shows it at the end of the permissions, as a `t` when everyone else can execute the file and as a `T` when they cannot.

- `mode: 755` gives `1363` (`--wxrw--wt`): the owner can change and execute the file, the group can read and change it, and everyone else can change and execute it.
- `mode: 750` gives `1356` (`--wxr-xrwT`): the owner can change and execute the file, the group can read and execute it, and everyone else can read and change it, although the playbook keeps them out.
- `mode: 775` gives `1407` (`-r-----rwt`): the owner can only read the file, the group has no access, and everyone else can read, change and execute it.
- `mode: 770` gives `1402` (`-r------wT`): the owner can only read the file, the group has no access, and everyone else can change it, although the playbook keeps them out.

The playbook ends without an error, and root can still read and change the file, so the problem is easy to miss.

An attacker needs an account on the server, or control of a low-privileged program that runs there, such as a web application with a vulnerability. Then the attacker can:

- Add a command to a script that root runs, for example a backup that starts every night. The command runs as root, and the attacker controls the server.
- Change the code or the configuration of an application.
- Add a file to a directory, when a task with `state: directory` gave it such a mode. For example, a login shell of `sh` or `bash` runs every `.sh` file in `/etc/profile.d`. The next login of root then runs the new file as root. The sticky bit does not prevent this. It only stops users from deleting or renaming the files of others.

The following task installs a script that every user can change:

```yaml
- name: Install the backup script
  ansible.builtin.copy:
    src: backup.sh
    dest: /usr/local/bin/backup.sh
    owner: root
    group: root
    mode: 755
```
