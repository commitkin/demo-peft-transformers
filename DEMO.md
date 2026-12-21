# PEFT cartridge tests against Transformers

[Commitkin](https://www.commitkin.com) runs this independent comparison for Transformers and PEFT maintainers. The [producer demo](https://github.com/commitkin/demo-transformers) packages [Transformers #50585](https://github.com/huggingface/transformers/pull/50585). The upstream projects have not sponsored the replay.

The snapshot preserves [PEFT cd9aa480b1a0](https://github.com/huggingface/peft/tree/cd9aa480b1a0003fd6cac6ce234425a50cfaca8b) source, packaging, license, README, pytest configuration, conftest, test module, tests package initializer and helper unchanged. Only these two existing cases run.

```sh
python -m pytest 'tests/test_cartridge.py::test_cartridge_forward_and_save_load[0]' 'tests/test_cartridge.py::test_cartridge_forward_and_save_load[2]'
```

The [November 15 job](https://github.com/huggingface/peft/actions/runs/43675184338/job/132693654647) installed a later Transformers main revision, 3a134bc37f7c, on Python 3.11. This narrower replay uses CPython 3.13.13 and a reconstructed hashed requirements.txt in place of the unpinned list. Each offline run replaces locked Transformers 5.22.0 with the built development wheel. The probe checks the imported OPT and Transformers files against that wheel. PEFT installs editable from this snapshot.

The temporary CPU image fetches and checksums [the exact tiny OPT fixture](https://huggingface.co/peft-internal-testing/tiny-random-OPTForCausalLM/tree/6dbfc797d40268c2f04755d6dddcb462f6e30d79) before network isolation. The historical log does not identify its fixture revision. No model files are distributed here. No remote model code is enabled. Offline saves may emit a PEFT UserWarning about skipping a remote vocabulary check. The original Transformers warning policy remains active.

See [PEFT #4165](https://github.com/huggingface/peft/pull/4165) for the subsequent fix. It selects the new name starting with Transformers 5.24.0.dev0. The demo revisions report 5.23.0.dev0, so the separate local control restores the old OPT forward input and passes its value to the renamed internal cache parameter.
