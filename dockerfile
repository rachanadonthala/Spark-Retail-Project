FROM apache/spark:3.5.1

USER root

# Install AWS CLI
RUN apt-get update && \
    apt-get install -y python3-pip curl && \
    pip3 install awscli && \
    apt-get clean

# Verify installation
RUN aws --version

USER spark