FROM python:3.10-slim

# set working directory in the container
WORKDIR /app

# Install hanya dependesi yang dibutuhkan app.py
RUN pip install pandas

# Salin seluruh file proyek dari laptop ke container
COPY .  .

# Buat Folder output di dalma container agar pandas tidak error
RUN mkdir -p /app

# Jalankan 
CMD ["python", "app.py"]