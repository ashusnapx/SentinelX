FROM golang:1.20-alpine

WORKDIR /app

COPY go.mod .
# COPY go.sum .  # created after tidy

# Just create a dummy file to avoid error if go.sum doesn't exist yet, 
# or run go mod tidy in the build process
RUN go mod download

COPY . .
RUN go build -o sentinelx-blockchain

CMD ["./sentinelx-blockchain"]
