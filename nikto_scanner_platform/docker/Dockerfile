FROM perl:5.38-slim

RUN apt-get update && apt-get install -y \
    git libnet-ssleay-perl openssl libssl-dev wget && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /opt
RUN git clone https://github.com/sullo/nikto.git

WORKDIR /opt/nikto/program
RUN chmod +x nikto.pl && ./nikto.pl -update

WORKDIR /work
ENTRYPOINT ["/opt/nikto/program/nikto.pl"]
