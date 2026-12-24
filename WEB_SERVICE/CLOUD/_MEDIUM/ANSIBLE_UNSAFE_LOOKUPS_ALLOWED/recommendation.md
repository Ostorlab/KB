Remove the option from `ansible.cfg`, or set it to `False`, which is the default value:

```ini
[defaults]
allow_unsafe_lookups = False
```

- Check the value that Ansible really uses with `ansible-config dump | grep -i unsafe_lookups`, also on the machine that runs the pipeline. Another `ansible.cfg` than the one of the repository can be in use, for example with `ANSIBLE_CONFIG`.
- When one lookup really returns templates that you wrote, allow it for this lookup only, as in `{{ lookup('ansible.builtin.file', 'templates/notes.j2', allow_unsafe=True) }}`. The templates of this file are then executed, so do this only for a source that nobody else can change.
- Prefer `ansible.builtin.template` or a variable file to keep the templates in the repository.
