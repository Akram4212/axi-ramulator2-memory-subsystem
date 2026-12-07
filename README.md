# AXI–Ramulator2 Memory Subsystem Integration

This project implements and evaluates a scalable non-blocking DRAM memory subsystem using a SystemVerilog AXI wrapper connected to Ramulator2 through a DPI-C bridge.

The goal was to replace fixed-latency memory modeling with a cycle-accurate DRAM backend capable of modeling realistic timing behavior, request scheduling, backpressure, row-buffer effects, bank conflicts, and memory-configuration tradeoffs.

## Key Features

- SystemVerilog AXI wrapper connected to C++ Ramulator2 through DPI-C
- Cycle-accurate DRAM timing model
- Configurable DDR4 and HBM3 memory backends
- Single-beat and burst transaction support
- Read reorder buffer for out-of-order memory responses
- Write handling with byte-level masking
- Backpressure and flow-control support
- Shadow-memory validation for read/write correctness
- Stress tests for read-after-write dependencies, bidirectional traffic, outstanding requests, and burst modes

## Questa integration smoke test

The SystemVerilog testbench sent 128 requests through the DPI-C bridge, with concurrent reads and writes, backpressure, and up to 64 requests in flight. Shadow-memory checks compared returned read data with expected values. The integration was exercised with DDR4, DDR5, GDDR6, and HBM2 timing models.

## Key Results

- DDR4 1-channel 128-bit tile access improved throughput from 10.90 B/cycle to 15.18 B/cycle in single-beat mode.
- DDR4 1-channel 128-bit burst mode reached about 29.61–30.14 B/cycle.
- HBM3 configurations reached approximately 31.98–31.99 B/cycle.
- Multi-channel DDR4 and HBM3 reduced the impact of access-pattern differences by increasing available memory parallelism.

## My Contributions

- Designed the DPI-C communication flow
- Developed HBM3 support
- Integrated the Ramulator2 interface
- Designed configuration files for memory-model experimentation
- Supported performance analysis across DDR4 and HBM3 configurations

## Full Report

[Read the full report](docs/AXI_Ramulator2_Memory_Subsystem_Report.pdf) for the co-simulation framework and the DDR4 and HBM3 throughput study.