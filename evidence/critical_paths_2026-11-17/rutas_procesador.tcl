# Consulta una copia de la base ajustada. No ejecuta sintesis ni programacion.
load_package sta
load_package report
set project_directory [lindex $argv 0]
set architecture [lindex $argv 1]
set destination [lindex $argv 2]
file mkdir $destination
cd $project_directory
set qpf [lindex [glob *.qpf] 0]
project_open [file rootname $qpf] -current_revision
create_timing_netlist -model slow -temperature 85 -voltage 1100
read_sdc
update_timing_netlist
if {$architecture eq "single_cycle"} {
    set cpu [get_clocks {*cpu_pll*divclk*}]
} else {
    set cpu [get_clocks clk]
}
if {[get_collection_size $cpu] != 1} { error "Se esperaba un reloj de procesador" }
report_timing -setup -from $cpu -to $cpu -npaths 10 -detail full_path \
    -file [file join $destination cpu_setup.rpt]
report_timing -setup -rise_from $cpu -fall_to $cpu -npaths 3 -detail full_path \
    -file [file join $destination cpu_rise_fall.rpt]
report_timing -setup -fall_from $cpu -rise_to $cpu -npaths 3 -detail full_path \
    -file [file join $destination cpu_fall_rise.rpt]
report_clocks -file [file join $destination clocks.rpt]
delete_timing_netlist
project_close
puts "CPU_PATHS_COMPLETE"
