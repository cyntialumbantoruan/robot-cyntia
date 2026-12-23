# Panduan Kontribusi

## Penamaan branch
- `feature/<nama-fitur>` — fitur baru, contoh `feature/anti-windup`
- `fix/<nama-bug>` — perbaikan bug
- `hotfix/<nama>` — perbaikan darurat

## Format commit (Conventional Commits)
`tipe(lingkup): deskripsi`

| Tipe | Makna |
|------|-------|
| feat | fitur baru |
| fix | perbaikan bug |
| tune | penyesuaian parameter |
| refactor | perombakan tanpa mengubah perilaku |
| test | menambah/memperbaiki pengujian |
| docs | dokumentasi |
| ci | pipeline CI/CD |
| chore | pekerjaan rutin (struktur, konfigurasi) |

Lingkup menunjukkan lapisan: `fw`, `ctrl`, `nav`, `perception`.

## Prosedur review
1. Jangan push langsung ke `main` untuk fitur baru — buat branch dan Pull Request.
2. CI harus hijau.
3. Minimal satu rekan menyetujui PR sebelum merge.
