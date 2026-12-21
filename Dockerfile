FROM nginx:1.30.9-alpine
COPY site /usr/share/nginx/html
HEALTHCHECK --interval=15s --timeout=3s CMD wget -qO /dev/null http://127.0.0.1/ || exit 1
