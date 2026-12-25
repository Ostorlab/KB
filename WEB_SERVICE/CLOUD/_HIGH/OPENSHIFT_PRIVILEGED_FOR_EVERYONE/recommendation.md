**Give the constraint only to the service account that needs it, and leave the groups empty:**

=== "OpenShift"

	```yaml
	apiVersion: security.openshift.io/v1
	kind: SecurityContextConstraints
	metadata:
	  name: monitoring
	allowPrivilegedContainer: true
	allowHostDirVolumePlugin: true
	allowHostIPC: false
	allowHostNetwork: false
	allowHostPID: false
	allowHostPorts: false
	readOnlyRootFilesystem: true
	runAsUser:
	  type: RunAsAny
	seLinuxContext:
	  type: RunAsAny
	fsGroup:
	  type: RunAsAny
	supplementalGroups:
	  type: RunAsAny
	volumes:
	  - configMap
	  - hostPath
	  - secret
	users:
	  - system:serviceaccount:monitoring:agent
	groups: []
	```

- Set `allowPrivilegedContainer` to `false` when the program works without it. Most programs only need one capability, which `allowedCapabilities` can give, or a volume of the node, which `allowHostDirVolumePlugin` allows.
- Never change the constraints that OpenShift defines, such as `restricted-v2`, which all the accounts use. Create a new one for the program.
- Keep the program in its own project, where only administrators can create Pods. Everyone who can create a Pod there can use its service account.
- Look at who can run privileged containers now. `oc get scc -o yaml` shows the users and the groups of each constraint, and `oc adm policy who-can use scc <name>` shows the accounts that get it from a role.
