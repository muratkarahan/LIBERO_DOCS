# LIBERO FPGA KOD ÖRNEKLERİ

## 1. TCL ile Proje Oluşturma

\\\	cl
# Yeni proje oluştur
new_project \\
    -name "fpga_design" \\
    -location "./projects/fpga_design" \\
    -family "PolarFireSoC" \\
    -die "MPFS250T_ES" \\
    -package "FCG1152" \\
    -speed "-1"

# HDL kaynak dosyaları ekle
create_links \\
    -hdl_source {./src/top.v} \\
    -hdl_source {./src/controller.v} \\
    -hdl_source {./src/datapath.vhd}

# Constraint dosyaları ekle
create_links \\
    -sdc {./constraints/timing.sdc} \\
    -io_pdc {./constraints/io.pdc} \\
    -fp_pdc {./constraints/floorplan.pdc}
\\\

## 2. Verilog Modül Örneği

\\\erilog
// Basit AXI4-Lite Slave Interface
module axi4_lite_slave #(
    parameter DATA_WIDTH = 32,
    parameter ADDR_WIDTH = 12
)(
    // Global signals
    input  wire                     ACLK,
    input  wire                     ARESETn,
    
    // Write address channel
    input  wire [ADDR_WIDTH-1:0]   AWADDR,
    input  wire                     AWVALID,
    output reg                      AWREADY,
    
    // Write data channel  
    input  wire [DATA_WIDTH-1:0]   WDATA,
    input  wire [DATA_WIDTH/8-1:0] WSTRB,
    input  wire                     WVALID,
    output reg                      WREADY,
    
    // Write response channel
    output reg  [1:0]               BRESP,
    output reg                      BVALID,
    input  wire                     BREADY,
    
    // Read address channel
    input  wire [ADDR_WIDTH-1:0]   ARADDR,
    input  wire                     ARVALID,
    output reg                      ARREADY,
    
    // Read data channel
    output reg  [DATA_WIDTH-1:0]   RDATA,
    output reg  [1:0]               RRESP,
    output reg                      RVALID,
    input  wire                     RREADY
);

// Register bank
reg [DATA_WIDTH-1:0] registers [0:255];

// Write logic
always @(posedge ACLK or negedge ARESETn) begin
    if (!ARESETn) begin
        AWREADY <= 1'b0;
        WREADY  <= 1'b0;
        BVALID  <= 1'b0;
    end else begin
        // Write address ready
        if (AWVALID && !AWREADY)
            AWREADY <= 1'b1;
        else if (BREADY && BVALID)
            AWREADY <= 1'b0;
            
        // Write data ready  
        if (WVALID && !WREADY)
            WREADY <= 1'b1;
        else if (BREADY && BVALID)
            WREADY <= 1'b0;
            
        // Write response
        if (AWREADY && WREADY && !BVALID) begin
            registers[AWADDR[9:2]] <= WDATA;
            BRESP <= 2'b00; // OKAY
            BVALID <= 1'b1;
        end else if (BREADY) begin
            BVALID <= 1'b0;
        end
    end
end

// Read logic
always @(posedge ACLK or negedge ARESETn) begin
    if (!ARESETn) begin
        ARREADY <= 1'b0;
        RVALID  <= 1'b0;
    end else begin
        // Read address ready
        if (ARVALID && !ARREADY)
            ARREADY <= 1'b1;
        else if (RREADY && RVALID)
            ARREADY <= 1'b0;
            
        // Read data  
        if (ARREADY && !RVALID) begin
            RDATA  <= registers[ARADDR[9:2]];
            RRESP  <= 2'b00; // OKAY
            RVALID <= 1'b1;
        end else if (RREADY) begin
            RVALID <= 1'b0;
        end
    end
end

endmodule
\\\

## 3. VHDL Entity Örneği

\\\hdl
-- FIFO Buffer
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;
use IEEE.NUMERIC_STD.ALL;

entity fifo_buffer is
    generic (
        DATA_WIDTH : integer := 32;
        FIFO_DEPTH : integer := 16
    );
    port (
        clk       : in  std_logic;
        rst_n     : in  std_logic;
        
        -- Write interface
        wr_en     : in  std_logic;
        wr_data   : in  std_logic_vector(DATA_WIDTH-1 downto 0);
        full      : out std_logic;
        
        -- Read interface  
        rd_en     : in  std_logic;
        rd_data   : out std_logic_vector(DATA_WIDTH-1 downto 0);
        empty     : out std_logic;
        
        -- Status
        data_count: out std_logic_vector(3 downto 0)
    );
end fifo_buffer;

architecture rtl of fifo_buffer is
    type mem_type is array (0 to FIFO_DEPTH-1) of std_logic_vector(DATA_WIDTH-1 downto 0);
    signal memory : mem_type;
    
    signal wr_ptr : unsigned(3 downto 0) := (others => '0');
    signal rd_ptr : unsigned(3 downto 0) := (others => '0');
    signal count  : unsigned(4 downto 0) := (others => '0');
    
begin

    -- Write process
    process(clk, rst_n)
    begin
        if rst_n = '0' then
            wr_ptr <= (others => '0');
        elsif rising_edge(clk) then
            if wr_en = '1' and count < FIFO_DEPTH then
                memory(to_integer(wr_ptr)) <= wr_data;
                wr_ptr <= wr_ptr + 1;
            end if;
        end if;
    end process;
    
    -- Read process
    process(clk, rst_n)
    begin
        if rst_n = '0' then
            rd_ptr <= (others => '0');
            rd_data <= (others => '0');
        elsif rising_edge(clk) then
            if rd_en = '1' and count > 0 then
                rd_data <= memory(to_integer(rd_ptr));
                rd_ptr <= rd_ptr + 1;
            end if;
        end if;
    end process;
    
    -- Counter update
    process(clk, rst_n)
    begin
        if rst_n = '0' then
            count <= (others => '0');
        elsif rising_edge(clk) then
            if wr_en = '1' and rd_en = '0' and count < FIFO_DEPTH then
                count <= count + 1;
            elsif wr_en = '0' and rd_en = '1' and count > 0 then
                count <= count - 1;
            end if;
        end if;
    end process;
    
    -- Output signals
    full  <= '1' when count = FIFO_DEPTH else '0';
    empty <= '1' when count = 0 else '0';
    data_count <= std_logic_vector(count(3 downto 0));
    
end rtl;
\\\

## 4. SDC Constraint Örneği

\\\	cl
# Timing Constraints (SDC)

# Saat tanımlamaları
create_clock -name {sys_clk} -period 10.000 -waveform {0 5} [get_ports {clk}]
create_clock -name {ddr_clk} -period 2.500 -waveform {0 1.25} [get_ports {ddr_ck_p}]

# Generated clocks
create_generated_clock -name {pll_clk1} \\
    -source [get_pins {pll_inst/CLKIN}] \\
    -multiply_by 4 \\
    -divide_by 1 \\
    [get_pins {pll_inst/CLKOUT0}]

# Input delays
set_input_delay -clock {sys_clk} -max 2.0 [get_ports {data_in[*]}]
set_input_delay -clock {sys_clk} -min 0.5 [get_ports {data_in[*]}]

# Output delays
set_output_delay -clock {sys_clk} -max 3.0 [get_ports {data_out[*]}]
set_output_delay -clock {sys_clk} -min 0.5 [get_ports {data_out[*]}]

# Clock groups (asynchronous)
set_clock_groups -asynchronous \\
    -group [get_clocks {sys_clk}] \\
    -group [get_clocks {ddr_clk}]

# False paths
set_false_path -from [get_ports {rst_n}]
set_false_path -to [get_ports {debug_out[*]}]

# Multicycle paths
set_multicycle_path -setup 2 -from [get_registers {slow_logic/*}] -to [get_registers {fast_logic/*}]
set_multicycle_path -hold 1 -from [get_registers {slow_logic/*}] -to [get_registers {fast_logic/*}]
\\\

## 5. IO PDC Constraint Örneği

\\\	cl
# I/O Constraints (PDC)

# Clock pins
set_io -port_name {clk} \\
    -pin_name {G12} \\
    -fixed true \\
    -io_std {LVCMOS33} \\
    -DIRECTION {INPUT}

# Reset pin
set_io -port_name {rst_n} \\
    -pin_name {H13} \\
    -fixed true \\
    -io_std {LVCMOS33} \\
    -DIRECTION {INPUT}

# Data bus
set_io -port_name {data_in[0]} -pin_name {A1} -fixed true -io_std {LVCMOS33}
set_io -port_name {data_in[1]} -pin_name {A2} -fixed true -io_std {LVCMOS33}
set_io -port_name {data_in[2]} -pin_name {A3} -fixed true -io_std {LVCMOS33}
set_io -port_name {data_in[3]} -pin_name {A4} -fixed true -io_std {LVCMOS33}

# DDR4 interface  
set_io -port_name {ddr_ck_p} -pin_name {K1} -fixed true -io_std {SSTL15_II}
set_io -port_name {ddr_ck_n} -pin_name {K2} -fixed true -io_std {SSTL15_II}
set_io -port_name {ddr_dq[0]} -pin_name {L1} -fixed true -io_std {SSTL15_II}

# Set drive strength
set_io -port_name {data_out[*]} -drive_strength {12}

# Set slew rate
set_io -port_name {data_out[*]} -slew {SLOW}
\\\

## 6. Libero Build Script

\\\	cl
#!/usr/bin/tclsh

# Complete Libero Build Script

# Proje bilgileri
set project_name "my_fpga_design"
set project_location "./build"
set family "PolarFireSoC"
set die "MPFS250T_ES"

# Yeni proje oluştur
new_project \\
    -name \ \\
    -location \ \\
    -family \ \\
    -die \ \\
    -package "FCG1152" \\
    -speed "-1"

# Kaynak dosyaları ekle
create_links -hdl_source {./src/top.v}
create_links -hdl_source {./src/axi_slave.v}
create_links -hdl_source {./src/fifo.vhd}

# Constraint dosyaları ekle  
create_links -sdc {./constraints/timing.sdc}
create_links -io_pdc {./constraints/io.pdc}

# IP core'ları yapılandır
configure_tool -name {SYNTHESIZE} \\
    -params {SYNPLIFY_OPTIONS:set_option -frequency 200}

configure_tool -name {PLACEROUTE} \\
    -params {TDPR:true} \\
    -params {PDPR:false}

# Design flow'u çalıştır
puts "Running Synthesis..."
run_tool -name {SYNTHESIZE}

puts "Running Place and Route..."
run_tool -name {PLACEROUTE}

puts "Running Timing Verification..."
run_tool -name {VERIFYTIMING}

# Raporları oluştur
puts "Generating Reports..."
run_tool -name {GENERATEPROGRAMMINGFILE}

# Bitstream oluştur
export_bitstream_file \\
    -file_name "./output/\.bit"

puts "Build completed successfully!"
\\\

## 7. Kullanışlı TCL Komutlar

\\\	cl
# Proje bilgilerini görüntüle
project_settings

# Tüm dosyaları listele
list_files

# Timing raporunu görüntüle
report_timing -analysis max -print_paths yes

# Kaynak kullanımı raporu
report_utilization

# Power analizi
report_power

# I/O raporunu al
report_io

# Projeyi kaydet
save_project

# Projeyi kapat
close_project
\\\

---
**Not:** Bu örnekler Libero SoC v2024.2 için hazırlanmıştır.
