"""Copia las bases ajustadas para consultar rutas sin alterar el experimento."""
import hashlib
import json
from pathlib import Path
import shutil
import tarfile

root = Path(__file__).resolve().parents[2]
source = root.parent / 'riscv-rv32im-fpga'
work = root / 'out_dir/correcciones_academicas/timing_work'
records = []
for arch in ['single_cycle', 'pipeline']:
    replica = source / 'results' / arch / 'replica_5'
    project = source / 'synthesis' / arch
    name = 'rv32im_' + arch
    def sha(p):
        with p.open('rb') as f:
            return hashlib.file_digest(f, 'sha256').hexdigest()
    assert sha(project / 'output_files' / (name + '.sof')) == sha(replica / (name + '.sof'))
    # Una repeticion del analisis cambia la fecha, pero conserva el ajuste y el bitstream.
    current_fit = (project / 'output_files' / (name + '.fit.summary')).read_text().splitlines()
    frozen_fit = (replica / 'fit.summary').read_text().splitlines()
    assert current_fit[1:] == frozen_fit[1:]
    destination = work / arch
    destination.mkdir(parents=True, exist_ok=True)
    with tarfile.open(replica / 'inputs.tar.gz') as archive:
        for member in archive.getmembers():
            assert (destination / member.name).resolve().is_relative_to(destination.resolve())
        archive.extractall(destination, filter='data')
    target = destination / 'synthesis' / arch
    for folder in ['db', 'incremental_db', 'output_files']:
        shutil.copytree(project / folder, target / folder, dirs_exist_ok=True)
    for extension in ['qpf', 'qsf']:
        if not (target / (name + '.' + extension)).exists():
            shutil.copy2(project / (name + '.' + extension), target)
    records.append({'architecture': arch, 'source_manifest_sha256': sha(replica / 'manifest.json'),
                    'sof_sha256': sha(replica / (name + '.sof')), 'copied_project': str(target)})
(work.parent / 'timing_provenance.json').write_text(json.dumps(records, indent=2), encoding='utf-8')
print(json.dumps(records, indent=2))
