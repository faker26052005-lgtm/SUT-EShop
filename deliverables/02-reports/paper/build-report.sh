#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SECTIONS_DIR="${SCRIPT_DIR}/sections"
OUTPUT_FILE="${1:-${SCRIPT_DIR}/paper-final-report.md}"

if [[ ! -d "${SECTIONS_DIR}" ]]; then
  echo "Lỗi: Không tìm thấy thư mục '${SECTIONS_DIR}'." >&2
  exit 1
fi

shopt -s nullglob
SECTION_FILES=("${SECTIONS_DIR}"/*.md)
shopt -u nullglob

if [[ ${#SECTION_FILES[@]} -eq 0 ]]; then
  echo "Lỗi: Không có file markdown nào trong '${SECTIONS_DIR}'." >&2
  exit 1
fi

TMP_FILE="$(mktemp)"
trap 'rm -f "${TMP_FILE}"' EXIT

first=true
for file in "${SECTION_FILES[@]}"; do
  if [[ "${first}" == true ]]; then
    first=false
  else
    printf "\n---\n\n" >> "${TMP_FILE}"
  fi
  # Chuẩn hóa đường dẫn tương đối từ sections/ sang paper/ và loại bỏ dòng trống thừa ở cuối mỗi file
  sed -e 's|(\.\./assets/|(assets/|g' -e 's|(\.\./materials/|(materials/|g' -e 's|(\.\./\.\./\.\./\.\./|(../../../|g' "${file}" | sed -e :a -e '/^\n*$/{$d;N;ba' -e '}' >> "${TMP_FILE}"
done

mv "${TMP_FILE}" "${OUTPUT_FILE}"
chmod 644 "${OUTPUT_FILE}"

echo "Đã gộp ${#SECTION_FILES[@]} phần thành công vào: ${OUTPUT_FILE}"
