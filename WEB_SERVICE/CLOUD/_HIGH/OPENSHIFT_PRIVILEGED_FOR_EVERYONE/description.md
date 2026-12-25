On OpenShift, a security context constraint decides what the Pods of an account may do. This one **allows privileged containers and is given to a group that has everyone**, such as `system:authenticated`, which has all the users and all the service accounts of the cluster.

A privileged container has almost none of the restrictions that separate it from its node. By default, each user of OpenShift can create a project and start Pods in it. So one user, or an attacker who has the password of one user, can:

- Start a privileged Pod and run commands as `root` on its node.
- Read the secrets, the tokens and the data of all the other Pods of this node.
- Use these tokens to take control of the whole cluster.

An application that may create Pods, such as a server that builds software, gets the same right. A vulnerability in it is enough to reach the nodes.

The following constraint is made for one monitoring agent, but every account can use it:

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
	users: []
	groups:
	  - system:authenticated
	```
