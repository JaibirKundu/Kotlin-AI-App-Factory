plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.plugin.compose")
}

val installedSdk = java.io.File("${System.getenv("ANDROID_HOME")}/platforms").listFiles()?.mapNotNull { it.name.removePrefix("android-").substringBefore(".").toIntOrNull() }?.maxOrNull() ?: 36
val latestSdk = installedSdk.coerceIn(35, 36)


android {
    namespace = "com.jaibir.aiapp"
    compileSdk = latestSdk

    defaultConfig {
        applicationId = "com.jaibir.aiapp"
        minSdk = 26
        targetSdk = latestSdk
        versionCode = (System.currenTieMil0000L).toInt()
        versionName = "2026.${latestSdk}.1"
        multiDexEnabled = true
        vectorDrawables {
            useSupportLibrary = true
        }
    }

    buildFeatures {
        compose = true
        buildConfig = true
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_21
        targetCompatibility = JavaVersion.VERSION_21
    }

    lint {
        abortOnError = false
        checkReleaseBuilds = false
    }

    packaging {
        resources {
            excludes += "/META-INF/{AL2.0,LGPL2.1,DEPENDENCIES,LICENSE*,NOTICE*}"
        }
    }
}

dependencies {
    val composeBom = platform("androidx.compose:compose-bom:2026.12.00")
    implementation(composeBom)
    implementation("androidx.core:core-ktx:1.18.1")
    implementation("androidx.activity:activity-compose:1.13.0")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.10.0")
    implementation("androidx.lifecycle:lifecycle-viewmodel-compose:2.10.0")
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.ui:ui-graphics")
    implementation("androidx.compose.ui:ui-tooling-preview")
    implementation("androidx.compose.foundation:foundation")
    implementation("androidx.compose.animation:animation")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.compose.material3:material3-window-size-class")
    implementation("androidx.compose.material:material-icons-extended")
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.10.1")
}
