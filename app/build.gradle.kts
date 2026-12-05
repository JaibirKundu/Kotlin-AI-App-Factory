plugins {
    id("com.android.application") version "9.5.3" apply false
    id("org.jetbrains.kotlin.plugin.compose") version "2.5.0" apply false
}

}

val latestSdk = (System.getenv("ANDROID_COMPILE_SDK")?.toIntOrNull() ?: 37).coerceAtLeast(37)

android {
    namespace = "com.jaibir.aiapp"
    compileSdk = latestSdk

    defaultConfig {
        applicationId = "com.jaibir.aiapp"
        minSdk = 26
        targetSdk = latestSdk
        versionCode = (System.currentTimeMillis() / 60000L).toInt()
        versionName = "2026.${latestSdk}.0"
        multiDexEnabled = true
    }

    buildFeatures {
        compose = true
        buildConfig = true
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_21
        targetCompatibility = JavaVersion.VERSION_21
    }

    packaging {
        resources {
            excludes += "/META-INF/{AL2.0,LGPL2.1}"
        }
    }
}

dependencies {
    val composeBom = platform("androidx.compose:compose-bom:2026.05.00")
    implementation(composeBom)
    implementation("androidx.core:core-ktx:1.16.0")
    implementation("androidx.activity:activity-compose:1.10.1")
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.ui:ui-graphics")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.compose.material3:material3-window-size-class")
    implementation("androidx.compose.material:material-icons-extended")
}
