# 로또 번호 생성기

한국 로또(6/45) 번호를 무작위로 생성하는 간단한 CLI 프로그램입니다.

## 실행 방법

```bash
python3 lotto_generator.py
```

여러 세트를 생성하려면:

```bash
python3 lotto_generator.py --count 5
```

같은 결과를 재현하려면 시드를 고정하세요:

```bash
python3 lotto_generator.py --count 3 --seed 2026
```
