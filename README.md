# WSN RL Benchmark

무선 센서 네트워크에서 클러스터 헤드를 정하는 세 정책을 비교합니다. 석사 논문에 공개된 12개 시뮬레이션 조건을 CSV로 옮기고, 비교 차트를 만드는 스크립트를 붙였습니다.

![1,000개 노드 조건에서 LEACH-RLC 940라운드, DQN 1,675라운드, Decision Transformer 2,277라운드](first-node-death.svg)

## 결과 읽기

- 최초 노드 방전 시점은 제안 정책이 DQN보다 12개 조건 모두에서, LEACH-RLC보다 11개 조건에서 늦었습니다. 노드 500개, 500 × 500 m, 초기 에너지 2 J에서는 LEACH-RLC가 290라운드, 제안 정책이 278라운드였습니다.
- 노드 1,000개, 100 × 100 m, 0.5 J에서 최초 방전은 940라운드에서 2,277라운드로 늦어졌습니다. 같은 조건의 평균 노드 수명은 제안 정책 2,418.55라운드, DQN 2,422.89라운드였습니다.

## 실행

Python 3 표준 라이브러리로 실행합니다.

```bash
python plot_results.py
```

[`results.csv`](results.csv)를 읽고 [`first-node-death.svg`](first-node-death.svg)를 다시 생성합니다. 기본 차트는 노드 1,000개, 100 × 100 m, 0.5 J 조건입니다. `--nodes`, `--area`, `--output`으로 다른 조건과 파일 경로를 지정할 수 있습니다. 예를 들어 `python plot_results.py --nodes 500 --area 500 --output 500-nodes.svg`를 실행하면 위의 예외 조건을 확인할 수 있습니다.

재현 범위는 공개 수치의 집계와 시각화입니다. 시뮬레이션과 모델 학습 조건은 [석사 논문 원문](https://dcoll.ajou.ac.kr/dcollection/srch/srchDetail/000000035524)을 참고하세요.
