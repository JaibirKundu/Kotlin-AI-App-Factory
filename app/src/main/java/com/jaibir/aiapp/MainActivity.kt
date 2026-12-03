package com.jaibir.aiapp

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import java.math.BigDecimal
import java.math.RoundingMode
import java.text.DecimalFormat

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme(
                colorScheme = if (isSystemInDarkTheme()) darkColorScheme() else lightColorScheme()
            ) {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = MaterialTheme.colorScheme.background
                ) {
                    LandConverterScreen()
                }
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun LandConverterScreen() {
    var inputValue by remember { mutableStateOf("1") }
    var selectedUnit by remember { mutableStateOf("Kanal") }
    var pricePerAcre by remember { mutableStateOf("1000000") }

    val units = listOf("Kanal", "Marla", "Acre (Killa)", "Sq Feet", "Sq Yards (Gaj)", "Hectare", "Karam")

    // Conversion logic using BigDecimal for zero rounding error
    // Base unit: Square Feet
    val sqFeetValue = remember(inputValue, selectedUnit) {
        val input = BigDecimal(inputValue.ifEmpty { "0" })
        when (selectedUnit) {
            "Kanal" -> input.multiply(BigDecimal("5445"))
            "Marla" -> input.multiply(BigDecimal("272.25"))
            "Acre (Killa)" -> input.multiply(BigDecimal("43560"))
            "Sq Feet" -> input
            "Sq Yards (Gaj)" -> input.multiply(BigDecimal("9"))
            "Hectare" -> input.multiply(BigDecimal("107639.1042"))
            "Karam" -> input.multiply(BigDecimal("30.25")) // Sarsahi / sq karam approx
            else -> input
        }
    }

    val kanal = sqFeetValue.divide(BigDecimal("5445"), 4, RoundingMode.HALF_UP)
    val marla = sqFeetValue.divide(BigDecimal("272.25"), 4, RoundingMode.HALF_UP)
    val acre = sqFeetValue.divide(BigDecimal("43560"), 4, RoundingMode.HALF_UP)
    val sqFt = sqFeetValue.setScale(2, RoundingMode.HALF_UP)
    val gaj = sqFeetValue.divide(BigDecimal("9"), 2, RoundingMode.HALF_UP)
    val hectare = sqFeetValue.divide(BigDecimal("107639.1042"), 6, RoundingMode.HALF_UP)

    val formatter = DecimalFormat("#,##,##0.00")
    val totalAmount = remember(acre, pricePerAcre) {
        val rate = BigDecimal(pricePerAcre.ifEmpty { "0" })
        acre.multiply(rate)
    }

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Haryana Land & Bigha Converter") },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primaryContainer,
                    titleContentColor = MaterialTheme.colorScheme.onPrimaryContainer
                )
            )
        }
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding)
                .padding(16.dp)
                .verticalScroll(rememberScrollState()),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            OutlinedTextField(
                value = inputValue,
                onValueChange = { inputValue = it },
                label = { Text("Enter Land Value") },
                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                modifier = Modifier.fillMaxWidth()
            )

            Text("Select Unit:", style = MaterialTheme.typography.titleMedium)
            
            // Simple unit selector chips/buttons
            Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                units.chunked(3).forEach { rowUnits ->
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        rowUnits.forEach { unit ->
                            Button(
                                onClick = { selectedUnit = unit },
                                colors = ButtonDefaults.buttonColors(
                                    containerColor = if (selectedUnit == unit)
                                        MaterialTheme.colorScheme.primary
                                    else
                                        MaterialTheme.colorScheme.surfaceVariant,
                                    contentColor = if (selectedUnit == unit)
                                        MaterialTheme.colorScheme.onPrimary
                                    else
                                        MaterialTheme.colorScheme.onSurfaceVariant
                                ),
                                modifier = Modifier.weight(1.8f)
                            ) {
                                Text(unit, style = MaterialTheme.typography.bodySmall)
                            }
                        }
                    }
                }
            }

            Divider(modifier = Modifier.padding(vertical = 8.dp))

            Text("Converted Results", style = MaterialTheme.typography.titleLarge)

            Card(
                modifier = Modifier.fillMaxWidth(),
                colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surfaceVariant)
            ) {
                Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    ResultRow("Acre (Killa):", "$acre")
                    ResultRow("Kanal:", "$kanal")
                    ResultRow("Marla:", "$marla")
                    ResultRow("Square Feet:", "$sqFt")
                    ResultRow("Square Yards (Gaj):", "$gaj")
                    ResultRow("Hectare:", "$hectare")
                }
            }

            Divider(modifier = Modifier.padding(vertical = 8.dp))

            Text("Live Land Price Calculator", style = MaterialTheme.typography.titleMedium)

            OutlinedTextField(
                value = pricePerAcre,
                onValueChange = { pricePerAcre = it },
                label = { Text("Price per Acre (₹)") },
                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                modifier = Modifier.fillMaxWidth()
            )

            Card(
                modifier = Modifier.fillMaxWidth(),
                colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.primaryContainer)
            ) {
                Column(modifier = Modifier.padding(16.dp)) {
                    Text("Total Estimated Amount:", style = MaterialTheme.typography.bodyMedium)
                    Text(
                        text = "₹ ${formatter.format(totalAmount)}",
                        style = MaterialTheme.typography.headlineMedium,
                        color = MaterialTheme.colorScheme.primary
                    )
                }
            }
        }
    }
}

@Composable
fun ResultRow(label: String, value: String) {
    Row(
        modifier = Modifier.fillMaxWidth(),
        horizontalArrangement = Arrangement.SpaceBetween
    ) {
        Text(text = label, style = MaterialTheme.typography.bodyLarge)
        Text(text = value, style = MaterialTheme.typography.bodyLarge, color = MaterialTheme.colorScheme.primary)
    }
}
