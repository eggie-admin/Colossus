# LuHm pipeline — outbound proxy environment for agent shells on the node.
# "Web traffic out through the forward proxy": every agent process that
# sources this file egresses via the node-local Squid forward lane
# (squid-forward-proxy.conf, port 3128). Loopback and the node's own
# addresses never proxy. No credentials in this file, ever — the forward
# lane authorizes by source network, not by secret.
#
# Install: /etc/profile.d/luhm-proxy.sh (and source from agent shells).

export http_proxy="http://127.0.0.1:3128"
export https_proxy="http://127.0.0.1:3128"
export HTTP_PROXY="http://127.0.0.1:3128"
export HTTPS_PROXY="http://127.0.0.1:3128"
export all_proxy="http://127.0.0.1:3128"
export ALL_PROXY="http://127.0.0.1:3128"
export no_proxy="localhost,127.0.0.1,::1"
export NO_PROXY="localhost,127.0.0.1,::1"
