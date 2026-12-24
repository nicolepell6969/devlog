# 📒 devlog

Catatan ngoding harian — satu entri singkat tiap hari, diperbarui otomatis
oleh GitHub Actions.

Lihat [`DEVLOG.md`](./DEVLOG.md) untuk semua entri.

## Cara kerja

`.github/workflows/devlog.yml` berjalan terjadwal tiap hari dan menambahkan
beberapa entri ke `DEVLOG.md` lewat `scripts/append_entry.py`.

### Atur / hentikan

- **Jumlah commit per hari**: ubah `COMMITS_PER_RUN` di `devlog.yml`.
- **Lama berjalan**: ubah `START_DATE` / `WINDOW_DAYS` di `devlog.yml`.
  Setelah jendela selesai, workflow menonaktifkan dirinya sendiri.
- **Stop sekarang**: Settings → Actions → disable workflow, atau hapus repo.
