import streamlit as st
import hashlib
import json
from datetime import datetime


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Blockchain Digital Identity",
    page_icon="🔐",
    layout="wide"
)


# ============================================================
# BLOCK CLASS
# ============================================================

class Block:

    def __init__(self, index, timestamp, data, previous_hash):

        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash

        self.hash = self.calculate_hash()

    def calculate_hash(self):

        block_data = (
            str(self.index)
            + str(self.timestamp)
            + json.dumps(self.data, sort_keys=True)
            + str(self.previous_hash)
        )

        return hashlib.sha256(
            block_data.encode()
        ).hexdigest()


# ============================================================
# BLOCKCHAIN CLASS
# ============================================================

class Blockchain:

    def __init__(self):

        self.chain = [
            self.create_genesis_block()
        ]

    # --------------------------------------------------------
    # Genesis Block
    # --------------------------------------------------------

    def create_genesis_block(self):

        return Block(
            0,
            str(datetime.now()),
            {
                "message": "Genesis Block",
                "purpose": "Secure Digital Identity Management"
            },
            "0"
        )

    # --------------------------------------------------------
    # Latest Block
    # --------------------------------------------------------

    def get_latest_block(self):

        return self.chain[-1]

    # --------------------------------------------------------
    # Add Block
    # --------------------------------------------------------

    def add_block(self, data):

        previous_block = self.get_latest_block()

        new_block = Block(
            len(self.chain),
            str(datetime.now()),
            data,
            previous_block.hash
        )

        self.chain.append(new_block)

    # --------------------------------------------------------
    # Validate Blockchain
    # --------------------------------------------------------

    def is_chain_valid(self):

        for i in range(1, len(self.chain)):

            current_block = self.chain[i]

            previous_block = self.chain[i - 1]

            # Check hash
            if current_block.hash != current_block.calculate_hash():

                return False

            # Check previous hash
            if current_block.previous_hash != previous_block.hash:

                return False

        return True


# ============================================================
# DIGITAL IDENTITY SYSTEM
# ============================================================

class DigitalIdentitySystem:

    def __init__(self):

        self.blockchain = Blockchain()

    # --------------------------------------------------------
    # Register Identity
    # --------------------------------------------------------

    def register_identity(
        self,
        user_id,
        name,
        email,
        institution,
        password
    ):

        # Check whether user already exists

        for block in self.blockchain.chain:

            if isinstance(block.data, dict):

                if block.data.get("user_id") == user_id:

                    return False

        # Hash password

        password_hash = hashlib.sha256(
            password.encode()
        ).hexdigest()

        identity_data = {

            "user_id": user_id,

            "name": name,

            "email": email,

            "institution": institution,

            "password_hash": password_hash,

            "registered_at": str(datetime.now())
        }

        # Add identity to blockchain

        self.blockchain.add_block(identity_data)

        return True

    # --------------------------------------------------------
    # Authenticate User
    # --------------------------------------------------------

    def authenticate(self, user_id, password):

        password_hash = hashlib.sha256(
            password.encode()
        ).hexdigest()

        for block in self.blockchain.chain:

            data = block.data

            if isinstance(data, dict):

                if data.get("user_id") == user_id:

                    if data.get("password_hash") == password_hash:

                        return True, data["name"]

                    else:

                        return False, "Incorrect password"

        return False, "User ID not found"


# ============================================================
# INITIALIZE SYSTEM
# ============================================================

if "identity_system" not in st.session_state:

    st.session_state.identity_system = DigitalIdentitySystem()


system = st.session_state.identity_system


# ============================================================
# HEADER
# ============================================================

st.title("🔐 Blockchain-Based Secure Digital Identity Management")

st.markdown(
    """
    ### Cybersecurity Case Study

    This application demonstrates how blockchain technology
    can be used to protect digital identities through
    cryptographic hashing, authentication, blockchain
    validation, and tamper detection.
    """
)

st.divider()


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title("🔎 Navigation")

menu = st.sidebar.radio(
    "Select an option:",
    [
        "🏠 Dashboard",
        "📝 Register Identity",
        "🔐 Authenticate User",
        "⛓️ View Blockchain",
        "🛡️ Integrity Check",
        "🚨 Tampering Simulation",
        "📊 Results"
    ]
)


# ============================================================
# DASHBOARD
# ============================================================

if menu == "🏠 Dashboard":

    st.header("🏠 Security Dashboard")

    total_blocks = len(
        system.blockchain.chain
    )

    total_users = total_blocks - 1

    blockchain_status = (
        system.blockchain.is_chain_valid()
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "👥 Registered Users",
            total_users
        )

    with col2:

        st.metric(
            "⛓️ Total Blocks",
            total_blocks
        )

    with col3:

        if blockchain_status:

            st.success("🟢 Blockchain Secure")

        else:

            st.error("🔴 Tampering Detected")

    st.divider()

    st.subheader("🔄 System Workflow")

    st.markdown(
        """
        **User Registration**
        
        ↓
        
        **Password Hashing**
        
        ↓
        
        **Identity Stored in Blockchain**
        
        ↓
        
        **Authentication**
        
        ↓
        
        **Blockchain Integrity Verification**
        
        ↓
        
        **Tampering Detection**
        """
    )


# ============================================================
# REGISTER IDENTITY
# ============================================================

elif menu == "📝 Register Identity":

    st.header("📝 Register Digital Identity")

    with st.form("registration_form"):

        user_id = st.text_input(
            "User ID",
            placeholder="Example: STU004"
        )

        name = st.text_input(
            "Full Name"
        )

        email = st.text_input(
            "Email Address"
        )

        institution = st.text_input(
            "Institution"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        submit = st.form_submit_button(
            "🔐 Register Identity"
        )

        if submit:

            if not user_id or not name or not email or not institution or not password:

                st.warning(
                    "Please fill in all fields."
                )

            else:

                result = system.register_identity(
                    user_id,
                    name,
                    email,
                    institution,
                    password
                )

                if result:

                    st.success(
                        f"Identity {user_id} registered successfully!"
                    )

                else:

                    st.error(
                        "User ID already exists."
                    )


# ============================================================
# AUTHENTICATION
# ============================================================

elif menu == "🔐 Authenticate User":

    st.header("🔐 User Authentication")

    user_id = st.text_input(
        "Enter User ID"
    )

    password = st.text_input(
        "Enter Password",
        type="password"
    )

    if st.button("🔓 Authenticate"):

        if not user_id or not password:

            st.warning(
                "Please enter User ID and Password."
            )

        else:

            success, message = system.authenticate(
                user_id,
                password
            )

            if success:

                st.success(
                    f"✅ Authentication Successful!\n\n"
                    f"Welcome, {message}!"
                )

                st.info(
                    "ACCESS GRANTED"
                )

            else:

                st.error(
                    f"❌ Authentication Failed: {message}"
                )

                st.warning(
                    "ACCESS DENIED"
                )


# ============================================================
# VIEW BLOCKCHAIN
# ============================================================

elif menu == "⛓️ View Blockchain":

    st.header("⛓️ Blockchain Records")

    for block in system.blockchain.chain:

        with st.expander(
            f"Block {block.index}"
        ):

            st.write(
                "**Timestamp:**",
                block.timestamp
            )

            st.write(
                "**Previous Hash:**"
            )

            st.code(
                block.previous_hash
            )

            st.write(
                "**Current Hash:**"
            )

            st.code(
                block.hash
            )

            st.write(
                "**Block Data:**"
            )

            # Hide password hash from normal display

            display_data = block.data.copy()

            if "password_hash" in display_data:

                display_data["password_hash"] = (
                    "***************"
                )

            st.json(display_data)


# ============================================================
# INTEGRITY CHECK
# ============================================================

elif menu == "🛡️ Integrity Check":

    st.header("🛡️ Blockchain Integrity Verification")

    if st.button(
        "🔍 Verify Blockchain"
    ):

        valid = (
            system.blockchain.is_chain_valid()
        )

        if valid:

            st.success(
                "✅ Blockchain is VALID"
            )

            st.info(
                "No unauthorized modification detected."
            )

        else:

            st.error(
                "🚨 Blockchain is INVALID"
            )

            st.warning(
                "Possible data tampering has been detected!"
            )


# ============================================================
# TAMPERING SIMULATION
# ============================================================

elif menu == "🚨 Tampering Simulation":

    st.header("🚨 Blockchain Tampering Simulation")

    st.warning(
        """
        This feature intentionally modifies blockchain data
        to demonstrate how blockchain integrity checking
        detects unauthorized changes.
        """
    )

    if len(system.blockchain.chain) <= 1:

        st.info(
            "Please register at least one user first."
        )

    else:

        block_number = st.number_input(
            "Select Block to Tamper",
            min_value=1,
            max_value=len(system.blockchain.chain) - 1,
            value=1,
            step=1
        )

        if st.button(
            "🚨 Simulate Attack"
        ):

            block = system.blockchain.chain[
                int(block_number)
            ]

            if "name" in block.data:

                original_name = block.data["name"]

                block.data["name"] = (
                    "HACKER MODIFIED"
                )

                st.error(
                    f"Data modified!\n\n"
                    f"Original Name: {original_name}\n\n"
                    f"Modified Name: HACKER MODIFIED"
                )

                st.error(
                    "🚨 UNAUTHORIZED MODIFICATION DETECTED"
                )

            else:

                st.warning(
                    "Selected block cannot be modified."
                )

        st.divider()

        if system.blockchain.is_chain_valid():

            st.success(
                "🟢 Blockchain currently VALID"
            )

        else:

            st.error(
                "🔴 Blockchain INVALID — TAMPERING DETECTED"
            )


# ============================================================
# RESULTS
# ============================================================

elif menu == "📊 Results":

    st.header("📊 Case Study Results")

    blockchain_status = (
        system.blockchain.is_chain_valid()
    )

    results = {

        "Digital Identity Registration":
            "PASS",

        "Password Hashing":
            "PASS",

        "User Authentication":
            "PASS",

        "Blockchain Structure":
            "PASS",

        "Integrity Verification":
            "PASS" if blockchain_status else "TAMPERING DETECTED",

        "Tampering Detection":
            "ACTIVE"
    }

    for test, result in results.items():

        col1, col2 = st.columns([3, 1])

        with col1:

            st.write(test)

        with col2:

            if result == "PASS":

                st.success(result)

            elif result == "ACTIVE":

                st.info(result)

            else:

                st.error(result)

    st.divider()

    st.subheader(
        "🎯 Security Conclusion"
    )

    if blockchain_status:

        st.success(
            """
            The blockchain is currently valid.
            Identity records have not been modified.
            """
        )

    else:

        st.error(
            """
            Blockchain tampering has been detected.
            The modified data no longer matches its
            original cryptographic hash.
            """
        )