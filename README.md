![Magdala Labs | Developer examples](docs/assets/inclination.png)

# Magdala Labs | Developer examples

Run the two examples independently on macOS or Linux. Each uses synthetic data. Neither needs a model or a cloud account. Start in a clean directory with `git clone https://github.com/Magda-la/examples.git` and run each block from its parent directory.

## Forecast monthly orders

Requires Git, Python 3.12 and a free loopback port 18495. The script starts [TokenFoundry](https://github.com/Magda-la/tokenfoundry), sends eight dated observations with the OpenAI SDK and shuts down the server. The first forecast should start with `1 month (2025-09): 28.000000`.

```sh
git clone https://github.com/Magda-la/tokenfoundry.git
cd tokenfoundry
unset PYTHONPATH PYTHONHOME
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-demo.txt
.venv/bin/python ../examples/forecast.py
```

## Verify a saved result

Install stable Rust, a C toolchain and `protoc`. Run the [Flashpoint](https://github.com/Magda-la/flashpoint) WebAssembly example, then look for `144` in the saved result. The script uses a private temporary ledger and removes it after lookup.

```sh
git clone https://github.com/Magda-la/flashpoint.git
cd flashpoint/engine
cargo build --locked
sh ../../examples/square.sh
```