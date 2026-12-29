# Claim Index

Upstream pin: 0085a1ff885d6a446369cf73a4430f75af22be55
Format: claim | citation | exact source substring checked by verify_upstream.py | harness case

- C01 | src/libxrpl/protocol/TxMeta.cpp:40-90 | `sfAffectedNodes` | affected_nodes
- C02 | src/libxrpl/protocol/TxMeta.cpp:40-90 | `sfTransactionIndex` | tx_index
- C03 | src/libxrpl/protocol/TxMeta.cpp:40-90 | `sfDeliveredAmount` | delivered_amount_field
- C04 | src/libxrpl/ledger/ApplyStateTable.cpp:120-150 | `TxMeta meta` | meta_construct
- C05 | src/libxrpl/ledger/ApplyStateTable.cpp:120-150 | `setDeliveredAmount` | set_delivered
- C06 | src/xrpld/rpc/detail/DeliveredAmount.cpp:100-130 | `canHaveDeliveredAmount` | can_have_delivered
- C07 | src/libxrpl/protocol/TxMeta.cpp:240-270 | `sfDeliveredAmount` | meta_serialize_delivered

Artifacts: REPORT.md, INDEX.md, harness.py, verify_upstream.py, logs/harness.log, logs/verify.log, logs/clean-rerun.log, logs/tamper.log, MANIFEST.sha256, .github/workflows/evidence.yml, .github/workflows/tamper.yml.
