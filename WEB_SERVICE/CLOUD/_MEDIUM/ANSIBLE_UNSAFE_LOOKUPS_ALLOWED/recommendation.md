Remove the option from `ansible.cfg`. The default value is `False`:

```ini
[defaults]
allow_unsafe_lookups = False
```

- When one lookup really returns templates that you wrote, allow it for this lookup only, with `allow_unsafe=True` in its call. Do this only for a source that nobody else can change.
- Prefer `ansible.builtin.template` or a variable file to keep the templates in the repository.
