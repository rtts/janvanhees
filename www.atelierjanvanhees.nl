server {
  server_name atelierjanvanhees.nl;
  rewrite ^(.*) http://www.atelierjanvanhees.nl$1 permanent;
}

server {
  server_name www.atelierjanvanhees.nl;
  client_max_body_size 10m;
  location / {
    include uwsgi_params;
    uwsgi_pass unix:/tmp/janvanhees.sock;
  }
  location /static {
    alias /home/www/janvanhees/static;
  }
  
  location /media {
    alias /srv/janvanhees;
  }
  
}
