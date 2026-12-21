import hashlib,zipfile,pathlib,importlib.metadata as m
import torch,peft,transformers
from transformers.models.opt import modeling_opt
print('CPU',torch.__version__,torch.cuda.is_available())
assert not torch.cuda.is_available()
with zipfile.ZipFile('/inputs/change.whl') as z:
 for module in [transformers,modeling_opt]:
  p=pathlib.Path(module.__file__)
  path=p.relative_to(m.distribution('transformers').locate_file(''))
  assert z.read(str(path))==p.read_bytes()
  print('FROM_WHEEL',p,hashlib.sha256(p.read_bytes()).hexdigest())
print('PEFT',peft.__version__,peft.__file__)
assert pathlib.Path(peft.__file__).resolve()==pathlib.Path('src/peft/__init__.py').resolve()
