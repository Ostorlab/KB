**Write the mode in quotes: `mode: "0755"`.** The quotes keep YAML from reading a decimal number. In quotes, the zero at the start is not necessary, but it shows that the number is a mode:

```yaml
- name: Install the backup script
  ansible.builtin.copy:
    src: backup.sh
    dest: /usr/local/bin/backup.sh
    owner: root
    group: root
    mode: "0755"
```

- The form with letters is also correct, and it cannot be read as a number: `mode: u=rwx,go=rx`.
- `mode: 0755`, with a zero and without quotes, also gives the right mode, because YAML 1.1 reads the octal number, which is 493 in decimal. Write quotes all the same: in ansible-core 2.18 and older, a template such as `mode: "{{ item.mode }}"` turns this number into the text `493`. This is not an octal number, so the task fails. Since version 2.19, a template keeps the number.
- When the mode comes from a variable, as in `mode: "{{ script_mode }}"`, write the quotes where the variable gets its value: `script_mode: "0755"`.
- Correct every mode without quotes, including the ones that do not make the file world-writable. `mode: 644` gives `1204`: the owner can change the file but not read it, the group has no access, and everyone else can read it. `mode: 600` gives `1130`: the owner can only execute the file, the group can change and execute it, and everyone else has no access.
- After you correct the playbook, run it with `--check --diff` first. This changes nothing on the servers. It shows the modes that change, such as `01363` to `0755`, and for the modules `copy` and `template` also the difference between the file on the server and its source. When somebody changed the content of a file, keep this output and find out what happened first, because the next run overwrites the file.
- Then run the corrected playbook on all the servers, because the files keep their wrong mode until the task runs again. A `copy` or `template` task with `force: false`, and an `unarchive` task with `creates`, skip a file that already exists. Correct the mode of such a file with the module `ansible.builtin.file`.

Look for these modes in the playbooks with `ansible-lint`, also in the pipeline. Its rule `risky-octal` needs no configuration, because it does not have the tag `opt-in`, as `ansible-lint -L` shows. This is its output for a playbook with the task of the description, without a configuration file:

```text
$ ansible-lint -f pep8 site.yml
site.yml:5: risky-octal: `mode: 755` should have a string value with leading zero `mode: "01363"` or use symbolic mode.
```

Do not copy the mode that it proposes. `"01363"` is the wrong mode again, and the rule accepts it, so nothing reports the problem anymore. Write `mode: "0755"` by hand. The rule looks at the modules `assemble`, `copy`, `file`, `replace` and `template`, so check the other modules, such as `get_url`, by hand.

Look on the servers for the files and the directories that still have such a mode. Run this command as root, because other users cannot read all the directories:

```sh
find / \( -path /proc -o -path /sys \) -prune -o \( -type f -o -type d \) -perm -1000 ! -perm 1777 -print
```

Every number from `512` to `777` gives a mode with the sticky bit, which a normal file does not have, so the command looks for this bit on all the mounted file systems. It leaves out the directories with the mode `1777`, such as `/tmp`. A few other directories of the system also have the sticky bit on purpose, such as `/var/spool/cron/crontabs`, so compare the result with the playbooks.

A number under `512` gives a mode without the sticky bit. For example, `mode: 500` gives `0764`, which lets the group change the file. The command does not find such a mode, so look for it in the playbooks.
