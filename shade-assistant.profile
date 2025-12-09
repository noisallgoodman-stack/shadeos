# Firejail profile - Shade-Assistant (net none)
include globals.local
net none
protocol unix,inet,inet6
nogroups
shell none
private-bin python3,espeak-ng,aplay
private-etc alternatives,asound.conf,pulse,machine-id
whitelist /usr/share/shade-assistant
read-only /usr/share/shade-assistant/models
seccomp
caps.drop all
nonewprivs
