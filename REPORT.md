# Postfiatd Transaction Metadata Evidence Pack

Upstream: postfiatorg/postfiatd
Pinned commit: 0085a1ff885d6a446369cf73a4430f75af22be55
Scope: result propagation, affected nodes, delivered amount, metadata ordering. No Discord.

## Method and limits

harness.py is a deterministic stdlib-only synthetic metadata model, not postfiatd execution. Claims map in INDEX.md to citations, exact substrings checked at the pin, and harness cases. Tamper workflow expected to fail.

## Claims

- C01: TxMeta stores affected nodes from sfAffectedNodes. Citation src/libxrpl/protocol/TxMeta.cpp:40-90; harness case affected_nodes.
- C02: TxMeta records transaction index sfTransactionIndex. Citation src/libxrpl/protocol/TxMeta.cpp:40-90; harness case tx_index.
- C03: TxMeta optionally carries sfDeliveredAmount. Citation src/libxrpl/protocol/TxMeta.cpp:40-90; harness case delivered_amount_field.
- C04: ApplyStateTable constructs TxMeta with tx id and sequence. Citation src/libxrpl/ledger/ApplyStateTable.cpp:120-150; harness case meta_construct.
- C05: ApplyStateTable sets delivered amount on metadata when present. Citation src/libxrpl/ledger/ApplyStateTable.cpp:120-150; harness case set_delivered.
- C06: canHaveDeliveredAmount gates delivered amount by type/result. Citation src/xrpld/rpc/detail/DeliveredAmount.cpp:100-130; harness case can_have_delivered.
- C07: TxMeta serialization writes sfDeliveredAmount when present. Citation src/libxrpl/protocol/TxMeta.cpp:240-270; harness case meta_serialize_delivered.

## Reproduce

python3 harness.py
python3 verify_upstream.py
sha256sum -c MANIFEST.sha256
