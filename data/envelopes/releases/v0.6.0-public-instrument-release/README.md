# Witness Register 0.6.0 transport cohort

The ten envelopes retain the exact bytes emitted by their native exporters.
Each subject is distinct. The [manifest](manifest.json) records the raw
envelope SHA-256, native report digest, executed recipe, and public source
custody. The [co-registration](co_registration.json) retains both states
and the held projection for transport inspection. See the
[release evidence and registrar decision](../../../../docs/releases/v0.6.0.md)
and the companion [Line Set reading](https://github.com/docxology/line_set/blob/2acf500243781f2e8d67b0ef83ed4ffa0af556f7/docs/manuscript/reading_record.json).

The logical Violet repository label in the manifest is `docxology/violet_line`
to match its native envelope identity. The current exports use these public
released sources and working papers.

| Instrument | Software | Working paper |
| --- | --- | --- |
| Violet | [v0.5.0](https://github.com/docxology/violet_line_public/releases/tag/v0.5.0) | [10.5281/zenodo.25069476](https://doi.org/10.5281/zenodo.25069476) |
| Copper | [v0.3.0](https://github.com/docxology/copper_line/releases/tag/v0.3.0) | [10.5281/zenodo.25069691](https://doi.org/10.5281/zenodo.25069691) |
| Iron | [v0.2.1](https://github.com/docxology/iron_line/releases/tag/v0.2.1) | [10.5281/zenodo.25069693](https://doi.org/10.5281/zenodo.25069693) |

The other seven source snapshots use the public commits in the manifest.
Blue, Green, and Silver supply public source references whose exact target
bytes were checked against the snapshots. Other exporters supply empty
reference lists. The envelope preserves whatever its exporter supplied.
The historical [element admission packet](../../../../docs/releases/v0.4.0.md)
records the earlier approved Violet, Copper, and Iron envelope custody.
