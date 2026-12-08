import org.jetbrains.kotlin.gradle.dsl.JvmTarget
import groovy.json.JsonSlurper
import java.security.MessageDigest

plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.plugin.compose")
}
// Credentials exist only in the caller's environment; never print or persist their values.
val uploadEnvironment = listOf("BIBLEAPP_UPLOAD_KEYSTORE", "BIBLEAPP_UPLOAD_STORE_PASSWORD",
    "BIBLEAPP_UPLOAD_KEY_ALIAS", "BIBLEAPP_UPLOAD_KEY_PASSWORD").associateWith { System.getenv(it) }
val uploadSigningRequested = uploadEnvironment.values.any { !it.isNullOrBlank() }
if (uploadSigningRequested) {
    require(uploadEnvironment.values.all { !it.isNullOrBlank() }) {
        "Upload signing requires all four BIBLEAPP_UPLOAD_* environment variables; see release signing guide"
    }
    val uploadFile = file(uploadEnvironment.getValue("BIBLEAPP_UPLOAD_KEYSTORE")!!)
    require(uploadFile.isFile) { "Upload keystore file not found" }
    require(!uploadFile.canonicalFile.toPath().startsWith(rootDir.canonicalFile.toPath())) {
        "Keep the private upload keystore outside this repository"
    }
}
android {
    namespace = "vn.ngoiloibible"
    compileSdk = 36
    signingConfigs.getByName("debug") {
        // Keep the same local debug identity across SDK-home changes. Never copy keys into source control.
        System.getenv("BIBLEAPP_DEBUG_KEYSTORE")?.takeIf { it.isNotBlank() }?.let {
            storeFile = file(it)
        }
    }
    if (uploadSigningRequested) {
        signingConfigs.create("upload") {
            storeFile = file(uploadEnvironment.getValue("BIBLEAPP_UPLOAD_KEYSTORE")!!)
            storePassword = uploadEnvironment.getValue("BIBLEAPP_UPLOAD_STORE_PASSWORD")
            keyAlias = uploadEnvironment.getValue("BIBLEAPP_UPLOAD_KEY_ALIAS")
            keyPassword = uploadEnvironment.getValue("BIBLEAPP_UPLOAD_KEY_PASSWORD")
        }
    }
    defaultConfig {
        applicationId = "vn.ngoiloibible.app"
        minSdk = 26
        targetSdk = 36
        // Fixed development version. Release values are supplied only for an approved store build.
        versionCode = providers.gradleProperty("appVersionCode").orElse("5").get().toInt().also {
            require(it in 1..2_100_000_000) { "appVersionCode must be a valid positive Play version code" }
        }
        versionName = providers.gradleProperty("appVersionName").orElse("0.1.0").get().also {
            require(it.isNotBlank()) { "appVersionName must not be blank" }
        }
        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
    }
    buildTypes {
        debug {
            applicationIdSuffix = ".sample"
            versionNameSuffix = "-dev"
            resValue("string", "app_name", "Ngôi lời Bible Kinh Thánh")
        }
        release {
            if (uploadSigningRequested) signingConfig = signingConfigs.getByName("upload")
            isMinifyEnabled = true
            resValue("string", "app_name", "Ngôi lời Bible Kinh Thánh")
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
    }
    buildFeatures { compose = true; buildConfig = true; resValues = true }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    packaging { resources.excludes += "/META-INF/{AL2.0,LGPL2.1}" }
}
kotlin { compilerOptions { jvmTarget.set(JvmTarget.JVM_17) } }
dependencies {
    implementation(project(":core"))
    val composeBom = platform("androidx.compose:compose-bom:2025.09.01")
    implementation(composeBom)
    androidTestImplementation(composeBom)
    implementation("androidx.activity:activity-compose:1.11.0")
    implementation("androidx.lifecycle:lifecycle-viewmodel-compose:2.9.4")
    implementation("androidx.lifecycle:lifecycle-runtime-compose:2.9.4")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.compose.material:material-icons-extended")
    implementation("androidx.compose.ui:ui-tooling-preview")
    debugImplementation("androidx.compose.ui:ui-tooling")
    testImplementation("junit:junit:4.13.2")
    androidTestImplementation("androidx.test.ext:junit:1.3.0")
    androidTestImplementation("androidx.test:runner:1.7.0")
    androidTestImplementation("androidx.compose.ui:ui-test-junit4")
    debugImplementation("androidx.compose.ui:ui-test-manifest")
}
// Local release packaging is separate from publication approval and upload signing.
val verifyReleaseContent by tasks.registering {
    val source = rootProject.file("output/bible/android-full")
    val assets = file("src/release/assets")
    inputs.files(assets.resolve("bible_content.json"), assets.resolve("bible_content.manifest.json"),
        source.resolve("bible_content.json"), source.resolve("bible_content.manifest.json"))
    doLast {
        fun digest(bytes: ByteArray) = MessageDigest.getInstance("SHA-256").digest(bytes).joinToString("") { "%02x".format(it) }
        val asset = assets.resolve("bible_content.json")
        val metadata = assets.resolve("bible_content.manifest.json")
        check(asset.isFile && metadata.isFile) { "Run python scripts/android/prepare_release_content.py first" }
        val manifest = JsonSlurper().parse(metadata) as Map<*, *>
        check(manifest["purpose"] == "release_candidate_full_corpus" && manifest["packaging_variant"] == "release") { "Wrong release purpose" }
        check(manifest["release_ready"] == false && manifest["content_status"] == "full_corpus_unreviewed") { "Do not relabel content approval" }
        check(manifest["distribution_approval"] == "unverified_not_authorized_for_public_distribution") { "Unexpected approval metadata" }
        check(asset.readBytes().contentEquals(source.resolve("bible_content.json").readBytes())) { "Release corpus differs from canonical source" }
        check(manifest["asset_sha256"] == digest(asset.readBytes())) { "Release checksum mismatch" }
        check(manifest["source_manifest_sha256"] == digest(source.resolve("bible_content.manifest.json").readBytes())) { "Release manifest stale;regenerate it" }
        logger.lifecycle("Release content verified for local build;publication approval remains unverified.")
    }
}
tasks.matching { it.name == "preReleaseBuild" }.configureEach { dependsOn(verifyReleaseContent) }
dependencyLocking { lockAllConfigurations() }
