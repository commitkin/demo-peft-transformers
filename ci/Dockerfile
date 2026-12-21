FROM python:3.13.13-bookworm@sha256:0544e35a04d3d3272a5e180a402065bfa84402bf39431a727f8989e32ffce979
COPY requirements.txt /requirements.txt
RUN mkdir -p /opt/commitkin/wheels
RUN curl -qfsSL https://download-r2.pytorch.org/whl/cpu/torch-2.15.0%2Bcpu-cp313-cp313-manylinux_2_28_x86_64.whl -o /opt/commitkin/wheels/torch-2.15.0+cpu-cp313-cp313-manylinux_2_28_x86_64.whl
RUN echo "0f6f69701b2d38ddc412364dfb92e2e13e74960d33fa3573b4930ced626e81c7  /opt/commitkin/wheels/torch-2.15.0+cpu-cp313-cp313-manylinux_2_28_x86_64.whl" | sha256sum -c -
RUN python -m pip download --disable-pip-version-check --only-binary=:all: --require-hashes --no-cache-dir --find-links /opt/commitkin/wheels -d /opt/commitkin/wheels -r /requirements.txt
RUN mkdir -p /hf/hub/models--peft-internal-testing--tiny-random-OPTForCausalLM/refs /hf/hub/models--peft-internal-testing--tiny-random-OPTForCausalLM/snapshots/6dbfc797d40268c2f04755d6dddcb462f6e30d79
RUN printf %s 6dbfc797d40268c2f04755d6dddcb462f6e30d79 > /hf/hub/models--peft-internal-testing--tiny-random-OPTForCausalLM/refs/main
RUN curl -qfsSL https://huggingface.co/peft-internal-testing/tiny-random-OPTForCausalLM/resolve/6dbfc797d40268c2f04755d6dddcb462f6e30d79/config.json -o /hf/hub/models--peft-internal-testing--tiny-random-OPTForCausalLM/snapshots/6dbfc797d40268c2f04755d6dddcb462f6e30d79/config.json
RUN echo "d5b29cdcc893245612ad638e5a3255630346b9283bfb695b8c4463d61af17893  /hf/hub/models--peft-internal-testing--tiny-random-OPTForCausalLM/snapshots/6dbfc797d40268c2f04755d6dddcb462f6e30d79/config.json" | sha256sum -c -
RUN curl -qfsSL https://huggingface.co/peft-internal-testing/tiny-random-OPTForCausalLM/resolve/6dbfc797d40268c2f04755d6dddcb462f6e30d79/generation_config.json -o /hf/hub/models--peft-internal-testing--tiny-random-OPTForCausalLM/snapshots/6dbfc797d40268c2f04755d6dddcb462f6e30d79/generation_config.json
RUN echo "66144714d5c0d3b6ad0edbb40e56d1e755491e20bf1da2c6fe2c496183132222  /hf/hub/models--peft-internal-testing--tiny-random-OPTForCausalLM/snapshots/6dbfc797d40268c2f04755d6dddcb462f6e30d79/generation_config.json" | sha256sum -c -
RUN curl -qfsSL https://huggingface.co/peft-internal-testing/tiny-random-OPTForCausalLM/resolve/6dbfc797d40268c2f04755d6dddcb462f6e30d79/model.safetensors -o /hf/hub/models--peft-internal-testing--tiny-random-OPTForCausalLM/snapshots/6dbfc797d40268c2f04755d6dddcb462f6e30d79/model.safetensors
RUN echo "a8be3a9e6005cd2d9c2597f5af3b9743e03bf1adf8cdd847dfbc3a759e63ee0b  /hf/hub/models--peft-internal-testing--tiny-random-OPTForCausalLM/snapshots/6dbfc797d40268c2f04755d6dddcb462f6e30d79/model.safetensors" | sha256sum -c -
ENV HF_HOME=/hf HF_HUB_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 TRANSFORMERS_IS_CI=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 SOURCE_DATE_EPOCH=1794575941
