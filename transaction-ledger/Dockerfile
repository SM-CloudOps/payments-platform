FROM eclipse-temurin:17-jdk-jammy


WORKDIR /app

# Install curl once at build time (cleaner than doing it in healthcheck)
RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

COPY src/Main.java /app/Main.java

RUN javac Main.java

CMD ["java", "Main"]


